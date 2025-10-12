import random

question_templates = [
    "Can you give an example of {} in real life?",
    "Explain why {} is important in today's world.",
    "What is one practical application of {}?",
    "Describe {} using your own words in 2-3 sentences.",
    "How would you explain {} to a friend who has never heard of it?",
    "What are the key benefits or advantages of understanding {}?",
    "How does {} relate to other concepts you've learned?",
    "What might happen if {} didn't exist or work properly?",
    "Can you think of a creative way to use {} in solving a problem?",
    "What questions do you still have about {}?"
]

def generate_quiz_question(topic):
    """
    Generates a quiz question based on the learned topic.
    This simulates an MCP tool for educational assessment.
    """
    template = random.choice(question_templates)
    return template.format(topic)

def generate_multiple_choice_question(topic, context=""):
    """
    Generates a multiple choice question (future enhancement).
    """
    # This could be enhanced with AI generation in the future
    return {
        "question": f"Which of the following best describes {topic}?",
        "options": ["Option A", "Option B", "Option C", "Option D"],
        "correct": 0
    }
