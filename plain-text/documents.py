from typing import List
from langchain_core.documents import Document

_RAW_DOCUMENTS = [
    # --- Tech Docs (Programming & AI) ---
    {"content": "Python is a high-level, interpreted programming language known for readability.", "source": "tech_docs", "category": "tech", "level": "basic"},
    {"content": "Java is a class-based, object-oriented programming language designed to have fewer dependencies.", "source": "tech_docs", "category": "tech", "level": "basic"},
    {"content": "Deep Learning utilizes neural networks with multiple layers to model complex patterns.", "source": "ai_research", "category": "tech", "level": "advanced"},
    {"content": "Convolutional Neural Networks (CNNs) are primarily used for image processing and vision tasks.", "source": "ai_research", "category": "tech", "level": "advanced"},
    {"content": "Milvus is an open-source vector database built for scalable similarity search.", "source": "db_docs", "category": "tech", "level": "intermediate"},
    {"content": "PostgreSQL is a powerful, open-source object-relational database system.", "source": "db_docs", "category": "tech", "level": "intermediate"},
    {"content": "The error code 404 indicates that the requested resource was not found on the server.", "source": "web_standards", "category": "tech", "level": "basic"},
    {"content": "Kubernetes is an open-source container orchestration system for automating deployment.", "source": "devops_guide", "category": "tech", "level": "advanced"},
    {"content": "Retrieval Augmented Generation (RAG) combines LLMs with external knowledge bases.", "source": "ai_blog", "category": "tech", "level": "advanced"},
    {"content": "FastAPI is a modern web framework for building APIs with Python 3.6+ based on standard hints.", "source": "tech_docs", "category": "tech", "level": "intermediate"},
    
    # --- Food Scenarios ---
    {"content": "Pizza is a savory dish of Italian origin consisting of a round, flattened base of dough.", "source": "food_blog", "category": "food", "level": "basic"},
    {"content": "Sushi is a traditional Japanese dish of prepared vinegared rice, usually with some sugar and salt.", "source": "food_blog", "category": "food", "level": "intermediate"},
    {"content": "Tacos are a traditional Mexican dish consisting of a small hand-sized corn or wheat tortilla.", "source": "food_blog", "category": "food", "level": "basic"},
    {"content": "Pasta is a type of food typically made from an unleavened dough of wheat flour mixed with water or eggs.", "source": "food_blog", "category": "food", "level": "basic"},
    {"content": "A hamburger is a sandwich consisting of one or more cooked patties of ground meat, usually beef.", "source": "food_blog", "category": "food", "level": "basic"},
    {"content": "Ramen is a Japanese noodle soup. It consists of Chinese-style wheat noodles served in a meat or fish-based broth.", "source": "food_blog", "category": "food", "level": "intermediate"},
    {"content": "Croissant is a buttery, flaky, viennoiserie pastry of Austrian origin, named for its historical crescent shape.", "source": "food_blog", "category": "food", "level": "intermediate"},
    
    # --- Travel Scenarios ---
    {"content": "Paris is the capital and most populous city of France, known for the Eiffel Tower and Louvre.", "source": "travel_guide", "category": "travel", "level": "basic"},
    {"content": "Tokyo is the capital of Japan, blending the ultra-modern with traditional temples.", "source": "travel_guide", "category": "travel", "level": "basic"},
    {"content": "New York City comprises 5 boroughs sitting where the Hudson River meets the Atlantic Ocean.", "source": "travel_guide", "category": "travel", "level": "basic"},
    {"content": "Kyoto is famous for its classical Buddhist temples, gardens, imperial palaces, Shinto shrines and traditional wooden houses.", "source": "travel_guide", "category": "travel", "level": "intermediate"},
    {"content": "The Maldives is a tropical nation in the Indian Ocean known for its beaches, blue lagoons and extensive reefs.", "source": "travel_guide", "category": "travel", "level": "advanced"},
    {"content": "Java is an island of Indonesia, housing more than half of the Indonesian population.", "source": "travel_guide", "category": "travel", "level": "intermediate"},    

    # --- Ambiguous Terms & Distractors ---
    {"content": "Apple Inc. designs, manufactures and markets smartphones, personal computers, tablets, wearables and accessories.", "source": "tech_news", "category": "tech", "level": "basic"},
    {"content": "Apples are a popular fruit, containing antioxidants, vitamins, dietary fiber, and a range of other nutrients.", "source": "health_blog", "category": "food", "level": "basic"},
    {"content": "A python is a large non-venomous snake found in Africa, Asia, and Australia.", "source": "nature_guide", "category": "nature", "level": "basic"},
    {"content": "Blackberry makes smartphones and tablets, although it has largely pivoted to software and services.", "source": "tech_history", "category": "tech", "level": "intermediate"},
    {"content": "Blackberries are a delicious fruit often used in jams, pies, and desserts.", "source": "food_blog", "category": "food", "level": "basic"}
]

def load_documents() -> List[Document]:
    return [
        Document(
            page_content=item["content"],
            metadata={
                "source": item["source"],
                "category": item["category"],
                "level": item["level"],
            }
        )
        for item in _RAW_DOCUMENTS
    ]