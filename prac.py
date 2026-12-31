from src.ingestion.hashing import generate_content_hash

a = "Neural   networks learn patterns."
b = "Neural networks learn patterns."
c = "Neural networks learn representations."

print(generate_content_hash(a) == generate_content_hash(b))
print(generate_content_hash(a) == generate_content_hash(c))