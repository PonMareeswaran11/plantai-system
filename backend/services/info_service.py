import requests
from bs4 import BeautifulSoup
import re

WIKIPEDIA_BASE_URL = "https://en.wikipedia.org/wiki/"
HEADERS = {
    'User-Agent': 'PlantAI/1.0 (Educational Project; Contact: your.email@example.com)'
}

# Comprehensive plant information structure
def get_comprehensive_plant_info(plant_name):
    """
    Gather comprehensive information from multiple sources
    
    Args:
        plant_name: Name of the plant
        
    Returns:
        Dictionary with comprehensive plant information
    """
    print(f"🔍 Gathering comprehensive info for {plant_name}...")
    
    # Initialize comprehensive info structure
    plant_info = {
        'success': False,
        'plant_name': plant_name,
        'sources': [],
        'basic_info': {},
        'cultivation': {},
        'medicinal_uses': {},
        'culinary_uses': {},
        'environmental': {},
        'care_guide': {}
    }
    
    # Source 1: Wikipedia
    wiki_data = scrape_wikipedia(plant_name)
    if wiki_data['success']:
        plant_info['sources'].append('Wikipedia')
        plant_info['basic_info'] = wiki_data.get('basic_info', {})
        plant_info['cultivation'] = wiki_data.get('cultivation', {})
        plant_info['medicinal_uses'] = wiki_data.get('medicinal_uses', {})
        plant_info['culinary_uses'] = wiki_data.get('culinary_uses', {})
        plant_info['success'] = True
    
    # Enrich with botanical knowledge base
    botanical_data = get_botanical_knowledge(plant_name)
    if botanical_data:
        plant_info['care_guide'] = botanical_data.get('care_guide', {})
        plant_info['environmental'] = botanical_data.get('environmental', {})
        if 'Knowledge Base' not in plant_info['sources']:
            plant_info['sources'].append('Knowledge Base')
    
    # Generate comprehensive summary
    plant_info['comprehensive_summary'] = generate_comprehensive_summary(plant_info)
    
    return plant_info

def scrape_wikipedia(plant_name):
    """Enhanced Wikipedia scraping with detailed extraction"""
    try:
        formatted_name = plant_name.replace(" ", "_")
        url = WIKIPEDIA_BASE_URL + formatted_name
        
        print(f"📡 Fetching from Wikipedia: {url}")
        response = requests.get(url, headers=HEADERS, timeout=15)
        
        if response.status_code != 200:
            return {'success': False, 'error': 'Page not found'}
        
        soup = BeautifulSoup(response.text, 'lxml')
        
        # Extract comprehensive information
        data = {
            'success': True,
            'url': url,
            'basic_info': extract_basic_info(soup, plant_name),
            'cultivation': extract_cultivation_info(soup),
            'medicinal_uses': extract_medicinal_uses(soup),
            'culinary_uses': extract_culinary_uses(soup),
            'classification': extract_classification(soup),
            'description': extract_full_description(soup),
            'sections': extract_all_sections(soup)
        }
        
        print(f"✅ Wikipedia data extracted successfully")
        return data
        
    except Exception as e:
        print(f"❌ Wikipedia error: {str(e)}")
        return {'success': False, 'error': str(e)}

def extract_basic_info(soup, plant_name):
    """Extract basic plant information"""
    info = {
        'common_names': [],
        'description': '',
        'summary': '',
        'origin': '',
        'habitat': ''
    }
    
    # Get first paragraph as summary
    paragraphs = soup.find_all('p')
    for p in paragraphs[:3]:
        text = p.get_text().strip()
        if len(text) > 50:
            text = re.sub(r'\[\d+\]', '', text)
            if not info['summary']:
                info['summary'] = text[:500]
            info['description'] += text + ' '
    
    # Extract from infobox
    infobox = soup.find('table', {'class': 'infobox'})
    if infobox:
        rows = infobox.find_all('tr')
        for row in rows:
            header = row.find('th')
            data = row.find('td')
            if header and data:
                key = header.get_text().strip().lower()
                value = data.get_text().strip()
                
                if 'origin' in key or 'native' in key:
                    info['origin'] = value
                elif 'habitat' in key:
                    info['habitat'] = value
    
    return info

def extract_cultivation_info(soup):
    """Extract cultivation and growing information"""
    cultivation = {
        'growing_conditions': [],
        'soil_requirements': '',
        'water_needs': '',
        'sunlight': '',
        'temperature': '',
        'propagation': [],
        'care_tips': []
    }
    
    # Look for cultivation sections
    cultivation_keywords = ['cultivation', 'growing', 'propagation', 'care']
    
    for keyword in cultivation_keywords:
        heading = soup.find(['h2', 'h3'], string=re.compile(keyword, re.IGNORECASE))
        if heading:
            content = []
            for sibling in heading.find_next_siblings():
                if sibling.name in ['h2', 'h3']:
                    break
                if sibling.name == 'p':
                    text = sibling.get_text().strip()
                    text = re.sub(r'\[\d+\]', '', text)
                    if len(text) > 20:
                        content.append(text)
                elif sibling.name == 'ul':
                    items = sibling.find_all('li')
                    for item in items:
                        text = item.get_text().strip()
                        text = re.sub(r'\[\d+\]', '', text)
                        if len(text) > 10:
                            content.append(text)
            
            if 'cultivation' in keyword or 'growing' in keyword:
                cultivation['growing_conditions'] = content
            elif 'propagation' in keyword:
                cultivation['propagation'] = content
            elif 'care' in keyword:
                cultivation['care_tips'] = content
    
    return cultivation

def extract_medicinal_uses(soup):
    """Extract medicinal and health-related information"""
    medicinal = {
        'traditional_uses': [],
        'health_benefits': [],
        'active_compounds': [],
        'precautions': [],
        'research': []
    }
    
    # Look for medicinal sections
    medicinal_keywords = ['medicinal', 'traditional medicine', 'health', 'therapeutic', 'pharmacology']
    
    for keyword in medicinal_keywords:
        heading = soup.find(['h2', 'h3'], string=re.compile(keyword, re.IGNORECASE))
        if heading:
            content = extract_section_content(heading)
            
            if 'medicinal' in keyword.lower() or 'traditional' in keyword.lower():
                medicinal['traditional_uses'].extend(content)
            elif 'health' in keyword.lower():
                medicinal['health_benefits'].extend(content)
            elif 'compound' in keyword.lower() or 'chemical' in keyword.lower():
                medicinal['active_compounds'].extend(content)
    
    return medicinal

def extract_culinary_uses(soup):
    """Extract culinary and food-related information"""
    culinary = {
        'edible_parts': [],
        'preparation': [],
        'recipes': [],
        'nutrition': [],
        'flavor_profile': ''
    }
    
    # Look for culinary sections
    culinary_keywords = ['culinary', 'cooking', 'edible', 'food', 'cuisine', 'uses']
    
    for keyword in culinary_keywords:
        heading = soup.find(['h2', 'h3'], string=re.compile(keyword, re.IGNORECASE))
        if heading:
            content = extract_section_content(heading)
            
            if 'culinary' in keyword.lower() or 'cooking' in keyword.lower():
                culinary['preparation'].extend(content)
            elif 'edible' in keyword.lower():
                culinary['edible_parts'].extend(content)
            elif 'uses' in keyword.lower():
                for item in content:
                    if any(word in item.lower() for word in ['eat', 'cook', 'food', 'flavor']):
                        culinary['preparation'].append(item)
    
    return culinary

def extract_section_content(heading):
    """Extract all content from a section"""
    content = []
    for sibling in heading.find_next_siblings():
        if sibling.name in ['h2', 'h3']:
            break
        if sibling.name == 'p':
            text = sibling.get_text().strip()
            text = re.sub(r'\[\d+\]', '', text)
            if len(text) > 20:
                content.append(text)
        elif sibling.name == 'ul':
            items = sibling.find_all('li')
            for item in items:
                text = item.get_text().strip()
                text = re.sub(r'\[\d+\]', '', text)
                if len(text) > 10:
                    content.append(text)
    return content

def extract_all_sections(soup):
    """Extract all major sections for comprehensive coverage"""
    sections = {}
    headings = soup.find_all(['h2', 'h3'])
    
    for heading in headings:
        section_title = heading.get_text().strip()
        section_title = re.sub(r'\[edit\]', '', section_title)
        
        if section_title and len(section_title) > 2:
            content = extract_section_content(heading)
            if content:
                sections[section_title] = content[:3]
    
    return sections

def extract_classification(soup):
    """Extract scientific classification"""
    classification = {}
    infobox = soup.find('table', {'class': 'infobox'})
    
    if infobox:
        rows = infobox.find_all('tr')
        for row in rows:
            header = row.find('th')
            data = row.find('td')
            
            if header and data:
                key = header.get_text().strip().rstrip(':')
                value = data.get_text().strip()
                value = re.sub(r'\[\d+\]', '', value)
                value = value.split('\n')[0]
                
                if any(term in key.lower() for term in ['kingdom', 'clade', 'order', 'family', 'genus', 'species', 'division', 'class']):
                    classification[key] = value
    
    return classification

def extract_full_description(soup):
    """Extract comprehensive description"""
    description_parts = []
    paragraphs = soup.find_all('p')
    
    for p in paragraphs[:8]:
        text = p.get_text().strip()
        if len(text) > 50:
            text = re.sub(r'\[\d+\]', '', text)
            description_parts.append(text)
    
    return ' '.join(description_parts)

def get_botanical_knowledge(plant_name):
    """
    Get information from built-in botanical knowledge base
    Complete database for all 13 plant species
    """
    knowledge_base = {
        'Bamboo': {
            'care_guide': {
                'difficulty': 'Easy to Moderate',
                'watering': 'Water regularly during establishment (2-3 times weekly). Once established, bamboo is drought tolerant. Increase watering in hot, dry weather.',
                'sunlight': 'Full sun to partial shade. Requires 4-8 hours of sunlight daily for optimal growth.',
                'soil': 'Well-draining, slightly acidic to neutral soil (pH 6.0-6.5). Tolerates various soil types but prefers rich, loamy soil.',
                'temperature': 'Varies by species. Most temperate bamboos tolerate 0-100°F (-18 to 38°C). Tropical varieties prefer 60-90°F (15-32°C).',
                'fertilizer': 'Apply high-nitrogen fertilizer in spring (21-5-6 NPK ratio). Feed monthly during growing season.',
                'pruning': 'Remove dead, damaged, or weak culms annually. Thin overcrowded clumps every 2-3 years.',
                'pests': 'Generally pest-resistant. Watch for scale insects, mealybugs, and bamboo mites. Spider mites in dry conditions.'
            },
            'environmental': {
                'native_to': 'Asia, Africa, Americas, Australia',
                'hardiness_zones': 'Zones 5-11 (varies by species). Temperate: zones 5-9, Tropical: zones 10-11',
                'growth_rate': 'Very fast - some species can grow 3 feet per day! Most grow 2-5 feet annually.',
                'mature_size': '10-100 feet tall depending on species. Clumping types: 8-25 feet, Running types: 20-75 feet',
                'toxicity': 'Non-toxic to humans and pets. Young bamboo shoots are edible and nutritious.'
            }
        },
        'Curry_Leaf': {
            'care_guide': {
                'difficulty': 'Moderate',
                'watering': 'Water when top 1-2 inches of soil feels dry. Requires consistent moisture but avoid waterlogging. Water 2-3 times weekly in summer.',
                'sunlight': 'Full sun to partial shade. Needs 6-8 hours of direct sunlight daily for best leaf production.',
                'soil': 'Well-draining, nutrient-rich soil. Prefers slightly acidic to neutral pH (6.0-7.0). Add compost for nutrients.',
                'temperature': 'Tropical plant preferring 60-85°F (15-29°C). Cannot tolerate frost. Protect below 50°F (10°C).',
                'fertilizer': 'Feed every 2-3 weeks during growing season with balanced fertilizer (10-10-10). Reduce feeding in winter.',
                'pruning': 'Prune regularly to encourage bushy growth. Pinch growing tips. Harvest leaves frequently to promote new growth.',
                'pests': 'Watch for aphids, scale, spider mites, and whiteflies. Neem oil is effective for control.'
            },
            'environmental': {
                'native_to': 'India, Sri Lanka',
                'hardiness_zones': 'Zones 9-12. Can be grown indoors in cooler climates.',
                'growth_rate': 'Moderate to fast. Grows 4-6 feet annually under optimal conditions.',
                'mature_size': '6-15 feet tall outdoors, 3-6 feet in containers',
                'toxicity': 'Non-toxic. Leaves are edible and commonly used in South Asian cuisine. Safe for pets.'
            }
        },
        'Guava': {
            'care_guide': {
                'difficulty': 'Easy to Moderate',
                'watering': 'Water deeply 2-3 times per week during growing season. Established trees are drought-tolerant but produce better fruit with regular water.',
                'sunlight': 'Full sun required. Needs at least 6-8 hours of direct sunlight daily for fruiting.',
                'soil': 'Adaptable to various soils but prefers well-draining, rich loamy soil. pH 5.0-7.0. Tolerates sandy and clay soils.',
                'temperature': 'Prefers warm climates 73-82°F (23-28°C). Can tolerate brief periods down to 27°F (-3°C) when mature.',
                'fertilizer': 'Apply balanced fertilizer (6-6-6) every 1-2 months. Increase phosphorus during fruiting period.',
                'pruning': 'Prune after harvest to maintain shape and remove dead wood. Light pruning encourages fruiting.',
                'pests': 'Common pests include fruit flies, aphids, mealybugs, and scale. Caribbean fruit fly is major pest in some regions.'
            },
            'environmental': {
                'native_to': 'Central and South America, Caribbean',
                'hardiness_zones': 'Zones 9-11. Can be container-grown in cooler areas.',
                'growth_rate': 'Fast-growing. Can grow 3-4 feet per year.',
                'mature_size': '10-20 feet tall, 10-15 feet wide. Dwarf varieties: 6-10 feet',
                'toxicity': 'Non-toxic. Fruit is highly nutritious and safe for humans and pets. Rich in vitamin C.'
            }
        },
        'Hibiscus': {
            'care_guide': {
                'difficulty': 'Easy',
                'watering': 'Water deeply and regularly. Keep soil consistently moist but not waterlogged. Water daily in hot weather, 2-3 times weekly otherwise.',
                'sunlight': 'Full sun to partial shade. Requires 6+ hours of sunlight for abundant blooms. Tolerates afternoon shade in hot climates.',
                'soil': 'Well-draining, slightly acidic soil (pH 6.0-6.5). Rich in organic matter. Add compost annually.',
                'temperature': 'Tropical varieties prefer 60-90°F (15-32°C). Hardy varieties tolerate down to 20°F (-7°C).',
                'fertilizer': 'Feed weekly with balanced fertilizer during growing season. Use high-potassium formula for more blooms.',
                'pruning': 'Prune in early spring before new growth. Remove dead wood and shape plant. Deadhead spent blooms.',
                'pests': 'Watch for aphids, whiteflies, spider mites, and Japanese beetles. Hibiscus sawfly can defoliate plants.'
            },
            'environmental': {
                'native_to': 'Tropical and subtropical regions worldwide',
                'hardiness_zones': 'Tropical: zones 9-11, Hardy: zones 4-9',
                'growth_rate': 'Fast-growing. Can grow 2-3 feet annually.',
                'mature_size': '3-8 feet tall and wide (varies greatly by variety)',
                'toxicity': 'Non-toxic to humans. Flowers are edible (hibiscus tea). Mildly toxic to pets if ingested in large amounts.'
            }
        },
        'Jasmine': {
            'care_guide': {
                'difficulty': 'Easy to Moderate',
                'watering': 'Water regularly to keep soil moist but not soggy. Water 2-3 times weekly, more in hot weather. Reduce in winter.',
                'sunlight': 'Full sun to partial shade. Needs 6+ hours of sunlight for abundant flowering. Some varieties tolerate more shade.',
                'soil': 'Well-draining, fertile soil rich in organic matter. Slightly acidic to neutral pH (6.0-7.0).',
                'temperature': 'Most varieties prefer 60-75°F (15-24°C). Protect from frost. Some hardy types tolerate to 10°F (-12°C).',
                'fertilizer': 'Feed monthly during growing season with balanced fertilizer. Use bloom booster for more flowers.',
                'pruning': 'Prune after flowering to control size and shape. Remove dead or tangled vines. Light pruning encourages bushiness.',
                'pests': 'Susceptible to aphids, mealybugs, scale, and spider mites. Good air circulation prevents fungal issues.'
            },
            'environmental': {
                'native_to': 'Tropical and subtropical regions of Asia, Africa, Australia',
                'hardiness_zones': 'Most varieties: zones 7-10. Some hardy types to zone 6.',
                'growth_rate': 'Fast-growing vine. Can grow 12-24 inches annually.',
                'mature_size': '10-15 feet as vine, 3-10 feet as shrub depending on variety',
                'toxicity': 'Non-toxic to humans. Flowers are used in perfumes and tea. Mildly toxic to pets if ingested.'
            }
        },
        'Lemon': {
            'care_guide': {
                'difficulty': 'Moderate',
                'watering': 'Water deeply once weekly, more frequently in hot weather. Let top 2 inches of soil dry between waterings. Container plants need more frequent watering.',
                'sunlight': 'Full sun required. Needs 8-12 hours of direct sunlight daily for best fruit production.',
                'soil': 'Well-draining, slightly acidic soil (pH 5.5-6.5). Sandy loam is ideal. Citrus-specific potting mix for containers.',
                'temperature': 'Prefers 70-85°F (21-29°C) during day, 55-70°F (13-21°C) at night. Protect from frost below 28°F (-2°C).',
                'fertilizer': 'Use citrus-specific fertilizer high in nitrogen. Feed every 4-6 weeks during growing season. Slow-release formulas work well.',
                'pruning': 'Minimal pruning needed. Remove dead wood, crossing branches, and suckers. Light pruning after harvest to maintain shape.',
                'pests': 'Common pests: aphids, scale, spider mites, leaf miners, and citrus psyllids. Watch for citrus canker and greening disease.'
            },
            'environmental': {
                'native_to': 'South Asia (Northeast India, Northern Myanmar, China)',
                'hardiness_zones': 'Zones 9-11. Can be grown in containers and moved indoors in colder climates.',
                'growth_rate': 'Moderate. Grows 1-2 feet per year.',
                'mature_size': '10-20 feet tall outdoors, 6-10 feet in containers',
                'toxicity': 'Fruit is safe and nutritious. Plant oils and peel can be irritating to pets if ingested in large amounts.'
            }
        },
        'Mango': {
            'care_guide': {
                'difficulty': 'Moderate to Difficult',
                'watering': 'Water deeply but infrequently once established. Water weekly during dry periods. Reduce watering during flowering and fruiting.',
                'sunlight': 'Full sun required. Needs 8-12 hours of direct sunlight daily for best growth and fruiting.',
                'soil': 'Well-draining soil essential. Tolerates various soil types but prefers sandy loam. pH 5.5-7.5.',
                'temperature': 'Tropical tree preferring 70-100°F (21-38°C). Young trees damaged below 30°F (-1°C). Mature trees tolerate brief frost.',
                'fertilizer': 'Feed 3-4 times yearly with balanced fertilizer. Young trees need more nitrogen. Mature trees need potassium for fruiting.',
                'pruning': 'Prune young trees to establish strong structure. Minimal pruning for mature trees. Remove dead wood and crossed branches.',
                'pests': 'Susceptible to mango hoppers, scales, mealybugs, and fruit flies. Anthracnose is common fungal disease.'
            },
            'environmental': {
                'native_to': 'South Asia (India, Myanmar, Bangladesh)',
                'hardiness_zones': 'Zones 10-11. Strictly tropical, cannot survive frost.',
                'growth_rate': 'Moderate to fast. Grows 2-4 feet annually when young.',
                'mature_size': '30-100 feet tall, 30-40 feet wide (dwarf varieties: 10-20 feet)',
                'toxicity': 'Fruit is safe. Mango skin and sap contain urushiol (same as poison ivy) and can cause allergic reactions in sensitive people. Toxic to pets.'
            }
        },
        'Mentha': {
            'care_guide': {
                'difficulty': 'Very Easy',
                'watering': 'Keep soil consistently moist. Water regularly, especially in hot weather. Water 2-3 times weekly, daily in extreme heat.',
                'sunlight': 'Partial shade to full sun. 4-6 hours of sunlight daily. Benefits from afternoon shade in hot climates.',
                'soil': 'Rich, moist, well-draining soil. pH 6.0-7.0. Tolerates average soil but thrives in fertile, organic-rich soil.',
                'temperature': '65-70°F (18-21°C) optimal. Can tolerate light frost and temperatures down to 20°F (-7°C).',
                'fertilizer': 'Feed monthly during growing season with balanced fertilizer (10-10-10). Not heavy feeder.',
                'pruning': 'Prune regularly to encourage bushier growth and prevent flowering. Pinch growing tips. Harvest leaves frequently.',
                'pests': 'Watch for aphids, spider mites, whiteflies, and cutworms. Generally pest-resistant due to strong oils.'
            },
            'environmental': {
                'native_to': 'Europe, Asia, Africa, Australia, North America',
                'hardiness_zones': 'USDA zones 3-11 (varies by species)',
                'growth_rate': 'Fast - can become invasive. Spreads vigorously via rhizomes.',
                'mature_size': '1-2 feet tall, spreads indefinitely if not contained',
                'toxicity': 'Non-toxic to humans. Used culinarily and medicinally. Can cause mild stomach upset in pets if consumed in large quantities.'
            }
        },
        'Neem': {
            'care_guide': {
                'difficulty': 'Easy',
                'watering': 'Allow soil to dry between waterings. Drought tolerant once established. Water deeply but infrequently. Young trees need more water.',
                'sunlight': 'Full sun. Thrives in bright, direct light for 6-8 hours daily.',
                'soil': 'Well-draining sandy or loamy soil. Tolerates poor soil. pH 6.0-7.5.',
                'temperature': 'Prefers warm climates 65-95°F (18-35°C). Cannot tolerate frost. Protect below 35°F (2°C).',
                'fertilizer': 'Minimal feeding required. Light application of organic fertilizer annually. Too much fertilizer reduces medicinal properties.',
                'pruning': 'Prune to shape and remove dead, diseased branches. Can be pruned heavily. Best done after fruiting.',
                'pests': 'Naturally pest-resistant due to azadirachtin compound. Few pest problems. Mealy bugs occasionally.'
            },
            'environmental': {
                'native_to': 'Indian subcontinent (India, Myanmar, Bangladesh, Pakistan)',
                'hardiness_zones': 'Zones 10-12. Strictly tropical/subtropical. Container-grow in cold climates.',
                'growth_rate': 'Fast-growing. Can grow 3-5 feet per year when young.',
                'mature_size': '50-60 feet tall in native habitat, 20-30 feet in cultivation, 5-10 feet in containers',
                'toxicity': 'Generally safe. Neem oil widely used medicinally. Leaves and oil can be toxic to pets in large amounts.'
            }
        },
        'Papaya': {
            'care_guide': {
                'difficulty': 'Easy to Moderate',
                'watering': 'Water deeply and regularly. Keep soil moist but not waterlogged. Water 2-3 times weekly, more in hot weather. Reduce slightly during flowering.',
                'sunlight': 'Full sun required. Needs 6-8 hours of direct sunlight daily.',
                'soil': 'Well-draining, fertile soil rich in organic matter. pH 6.0-6.5. Cannot tolerate waterlogged conditions.',
                'temperature': 'Tropical plant preferring 70-90°F (21-32°C). Damaged below 32°F (0°C). Best growth at 77-86°F (25-30°C).',
                'fertilizer': 'Heavy feeder. Apply balanced fertilizer every 2 weeks. Increase nitrogen for young plants, phosphorus and potassium for fruiting.',
                'pruning': 'Minimal pruning needed. Remove dead leaves and spent fruit stalks. Some growers top the plant to encourage branching.',
                'pests': 'Susceptible to papaya fruit flies, aphids, whiteflies, and spider mites. Papaya ringspot virus is major disease.'
            },
            'environmental': {
                'native_to': 'Central America and Southern Mexico',
                'hardiness_zones': 'Zones 10-12. Strictly tropical. Cannot survive frost.',
                'growth_rate': 'Very fast-growing. Can grow 8-10 feet in first year!',
                'mature_size': '10-30 feet tall, 3-6 feet wide. Short-lived (typically 3-5 years)',
                'toxicity': 'Ripe fruit is safe and nutritious. Unripe fruit and leaves contain papain enzyme which can be irritating. Toxic to pets.'
            }
        },
        'Pomegranate': {
            'care_guide': {
                'difficulty': 'Easy',
                'watering': 'Water deeply once weekly. More frequent during fruit development. Drought tolerant once established. Reduce watering in winter.',
                'sunlight': 'Full sun required. Needs 6+ hours of direct sunlight daily for best fruiting.',
                'soil': 'Well-draining soil. Tolerates various soil types including heavy clay and alkaline soils. pH 5.5-7.5.',
                'temperature': 'Prefers hot, dry summers 85-95°F (29-35°C) and cool winters. Tolerates down to 10°F (-12°C) when dormant.',
                'fertilizer': 'Low to moderate feeder. Apply balanced fertilizer in spring. Avoid high nitrogen which reduces fruiting.',
                'pruning': 'Prune in late winter to remove suckers, dead wood, and crossed branches. Can be trained as tree or shrub.',
                'pests': 'Generally pest-resistant. Watch for pomegranate butterfly, aphids, and whiteflies. Bacterial blight can be problematic.'
            },
            'environmental': {
                'native_to': 'Middle East (Iran, Iraq) and Northern India',
                'hardiness_zones': 'Zones 7-11. Dwarf varieties suitable for containers in colder zones.',
                'growth_rate': 'Moderate. Grows 1-2 feet per year.',
                'mature_size': '12-20 feet tall and wide. Dwarf varieties: 3-6 feet',
                'toxicity': 'Fruit is safe and highly nutritious. High in antioxidants. Roots and stem can be toxic if ingested. Generally safe around pets.'
            }
        },
        'Rose': {
            'care_guide': {
                'difficulty': 'Moderate',
                'watering': 'Water deeply once or twice weekly. Avoid overhead watering to prevent fungal diseases. Water at soil level. Needs 1-2 inches per week.',
                'sunlight': 'Full sun required. At least 6 hours of direct sunlight daily for best blooming.',
                'soil': 'Rich, well-draining loamy soil. pH 6.0-6.5. Add compost and organic matter regularly.',
                'temperature': '60-75°F (15-24°C) optimal. Most varieties tolerate wide temperature range. Winter protection needed below 20°F (-7°C).',
                'fertilizer': 'Feed every 2-3 weeks during growing season with rose-specific fertilizer. Stop feeding 6 weeks before first frost.',
                'pruning': 'Prune in late winter or early spring. Remove dead wood, thin center, and shape plant. Deadhead spent blooms throughout season.',
                'pests': 'Common pests: aphids, Japanese beetles, spider mites, thrips. Diseases: black spot, powdery mildew, rust. Good air circulation prevents issues.'
            },
            'environmental': {
                'native_to': 'Asia, Europe, North America, Northwest Africa',
                'hardiness_zones': 'Zones 3-11 (varies widely by type). Hybrid teas: zones 5-9, Floribundas: zones 5-10, Shrub roses: zones 3-10',
                'growth_rate': 'Moderate. Grows 1-2 feet per year depending on variety.',
                'mature_size': '2-8 feet tall depending on variety. Climbers can reach 12-20 feet',
                'toxicity': 'Non-toxic to humans. Rose hips are edible and rich in vitamin C. Mildly toxic to pets - can cause stomach upset.'
            }
        },
        'Tulasi': {
            'care_guide': {
                'difficulty': 'Easy',
                'watering': 'Water regularly to keep soil moist but not waterlogged. Water 2-3 times weekly. Increase frequency in hot weather. Reduce in winter.',
                'sunlight': 'Full sun to partial shade. Requires 6-8 hours of sunlight daily for best growth and essential oil production.',
                'soil': 'Well-draining, fertile soil rich in organic matter. pH 6.0-7.5. Tolerates average garden soil.',
                'temperature': 'Tropical plant preferring 70-90°F (21-32°C). Cannot tolerate frost. Protect below 50°F (10°C).',
                'fertilizer': 'Feed every 2-3 weeks during growing season with balanced liquid fertilizer. Organic compost preferred.',
                'pruning': 'Pinch growing tips regularly to encourage bushiness. Remove flower buds to promote leaf growth. Harvest leaves frequently.',
                'pests': 'Watch for aphids, spider mites, Japanese beetles, and whiteflies. Generally pest-resistant due to strong aroma.'
            },
            'environmental': {
                'native_to': 'Indian subcontinent (India and Southeast Asia)',
                'hardiness_zones': 'Zones 10-11. Grow as annual in cooler zones or bring indoors.',
                'growth_rate': 'Fast-growing. Can grow 1-2 feet in a season.',
                'mature_size': '1-3 feet tall, 1-2 feet wide. Compact growth habit.',
                'toxicity': 'Non-toxic and considered sacred in Hindu culture. Leaves used medicinally and in cooking. Safe for humans. May cause mild stomach upset in pets.'
            }
        }
    }
    
    # Check if plant exists in knowledge base
    if plant_name in knowledge_base:
        print(f"✅ Found {plant_name} in botanical knowledge base")
        return knowledge_base[plant_name]
    
    # Return generic plant care if specific info not found
    print(f"⚠️ {plant_name} not in knowledge base, using generic care guide")
    return {
        'care_guide': {
            'difficulty': 'Varies by species',
            'watering': 'Keep soil evenly moist. Adjust based on plant needs and season.',
            'sunlight': 'Most plants need 4-6 hours of sunlight daily. Refer to plant-specific guides.',
            'soil': 'Well-draining soil rich in organic matter. Most plants prefer slightly acidic to neutral pH.',
            'temperature': 'Most plants prefer 65-75°F (18-24°C). Protect from extreme temperatures.',
            'fertilizer': 'Feed during growing season with appropriate fertilizer. Reduce feeding in dormant period.',
            'pruning': 'Remove dead or damaged parts regularly. Prune as needed for shape and health.',
            'pests': 'Monitor for common pests like aphids, mites, and scale. Treat promptly with appropriate methods.'
        },
        'environmental': {
            'note': 'Specific environmental information not available in knowledge base. Consult plant-specific resources.'
        }
    }

def generate_comprehensive_summary(plant_info):
    """Generate a comprehensive summary from all gathered information"""
    summary_parts = []
    
    # Basic description
    if plant_info.get('basic_info', {}).get('summary'):
        summary_parts.append(plant_info['basic_info']['summary'][:300])
    
    # Add cultivation note if available
    if plant_info.get('cultivation', {}).get('growing_conditions'):
        growing = plant_info['cultivation']['growing_conditions']
        if growing:
            summary_parts.append(f"Growing: {growing[0][:200]}")
    
    # Add medicinal use if available
    if plant_info.get('medicinal_uses', {}).get('traditional_uses'):
        medicinal = plant_info['medicinal_uses']['traditional_uses']
        if medicinal:
            summary_parts.append(f"Traditional Medicine: {medicinal[0][:200]}")
    
    return ' | '.join(summary_parts) if summary_parts else 'Comprehensive information gathered from multiple sources.'

def format_for_display(plant_info):
    """Format plant information for frontend display"""
    return {
        'success': plant_info['success'],
        'plant_name': plant_info['plant_name'],
        'sources': plant_info['sources'],
        'summary': plant_info.get('comprehensive_summary', ''),
        'classification': plant_info.get('classification', {}),
        'care_guide': plant_info.get('care_guide', {}),
        'cultivation': plant_info.get('cultivation', {}),
        'medicinal_uses': plant_info.get('medicinal_uses', {}),
        'culinary_uses': plant_info.get('culinary_uses', {}),
        'environmental': plant_info.get('environmental', {})
    }

# Backward compatibility - keep old function
def get_plant_info(plant_name):
    """Wrapper for backward compatibility"""
    comprehensive_data = get_comprehensive_plant_info(plant_name)
    
    # Format for old structure
    return {
        'success': comprehensive_data['success'],
        'plant_name': plant_name,
        'wikipedia_url': f"https://en.wikipedia.org/wiki/{plant_name.replace(' ', '_')}",
        'full_description': comprehensive_data.get('basic_info', {}).get('description', ''),
        'short_summary': comprehensive_data.get('basic_info', {}).get('summary', ''),
        'scientific_classification': comprehensive_data.get('classification', {}),
        'common_uses': comprehensive_data.get('culinary_uses', {}).get('preparation', [])
    }

def format_classification_for_display(classification):
    """Format classification data for frontend display"""
    if not classification:
        return []
    
    formatted = []
    for key, value in classification.items():
        formatted.append({
            'category': key,
            'details': value
        })
    
    return formatted
