from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
import torch

# Device configuration
device = 0 if torch.cuda.is_available() else -1
device_name = "cuda" if torch.cuda.is_available() else "cpu"

print(f"🤖 Loading FLAN-T5 model on {device_name}...")

# Load FLAN-T5 model (using base model for faster inference)
model_name = "google/flan-t5-base"

try:
    # Load tokenizer and model
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    
    # Create pipeline
    qa_pipeline = pipeline(
        "text2text-generation",
        model=model,
        tokenizer=tokenizer,
        device=device,
        max_length=200,
        do_sample=False
    )
    
    print(f"✅ FLAN-T5 model loaded successfully")
except Exception as e:
    print(f"❌ Error loading FLAN-T5: {str(e)}")
    qa_pipeline = None

def answer_question(question, context):
    """
    Answer a question based on provided context
    
    Args:
        question: User's question
        context: Plant information context
        
    Returns:
        Dictionary with answer and metadata
    """
    if not qa_pipeline:
        return {
            'success': False,
            'error': 'QA model not loaded'
        }
    
    try:
        # Build prompt with context
        prompt = build_prompt(question, context)
        
        print(f"💬 Question: {question}")
        
        # Generate answer
        result = qa_pipeline(
            prompt,
            max_length=200,
            min_length=20,
            do_sample=False,
            early_stopping=True
        )
        
        answer = result[0]['generated_text'].strip()
        
        print(f"✅ Answer generated: {answer[:100]}...")
        
        return {
            'success': True,
            'answer': answer,
            'model': model_name
        }
        
    except Exception as e:
        print(f"❌ Error generating answer: {str(e)}")
        return {
            'success': False,
            'error': f'Error generating answer: {str(e)}'
        }

def build_prompt(question, context):
    """
    Build an optimized prompt for FLAN-T5
    
    Args:
        question: User's question
        context: Plant information
        
    Returns:
        Formatted prompt string
    """
    # Extract relevant info from context
    plant_name = context.get('plant_name', 'Unknown')
    description = context.get('description', '')
    classification = context.get('classification', [])
    uses = context.get('uses', [])
    
    # Build context text
    context_parts = [f"Plant: {plant_name}"]
    
    if description:
        # Limit description length
        desc_text = description[:500] + "..." if len(description) > 500 else description
        context_parts.append(f"Description: {desc_text}")
    
    if classification:
        class_text = ", ".join([f"{c['category']}: {c['details']}" for c in classification[:5]])
        context_parts.append(f"Classification: {class_text}")
    
    if uses:
        uses_text = " ".join(uses[:3])[:300]
        context_parts.append(f"Uses: {uses_text}")
    
    context_str = " ".join(context_parts)
    
    # FLAN-T5 optimized prompt
    prompt = f"""Answer the following question based on the context provided. Be specific and concise.

Context: {context_str}

Question: {question}

Answer:"""
    
    return prompt

def generate_suggested_questions(plant_name, context):
    """
    Generate suggested questions based on plant information
    
    Args:
        plant_name: Name of the plant
        context: Plant information
        
    Returns:
        List of suggested questions
    """
    base_questions = [
        f"What are the medicinal uses of {plant_name}?",
        f"How do I grow {plant_name}?",
        f"What are the health benefits of {plant_name}?",
        f"Is {plant_name} safe to consume?",
        f"What is the scientific classification of {plant_name}?",
        f"Where does {plant_name} naturally grow?",
        f"What are the common uses of {plant_name}?",
        f"How do I care for {plant_name}?",
    ]
    
    # Return 4 random questions
    import random
    return random.sample(base_questions, min(4, len(base_questions)))

def extract_context_from_identification(identification):
    """
    Extract and format context from identification document
    
    Args:
        identification: MongoDB identification document
        
    Returns:
        Formatted context dictionary
    """
    wiki_info = identification.get('wikipedia_info', {})
    
    context = {
        'plant_name': identification.get('plant_name', 'Unknown'),
        'description': wiki_info.get('full_description', ''),
        'short_summary': wiki_info.get('short_summary', ''),
        'classification': wiki_info.get('scientific_classification', []),
        'uses': wiki_info.get('common_uses', []),
        'confidence': identification.get('confidence_score', 0)
    }
    
    return context
