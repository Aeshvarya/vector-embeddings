from sentence_transformers import SentenceTransformer   
from sentence_transformers import util

model = SentenceTransformer("all-MiniLM-L6-v2")   

s1 = "find the k-th smallest element in an array"
s2 = "my name is dug dug"


emb = model.encode( [s1,s2] , normalize_embeddings=True)

score = util.cos_sim(emb[0], emb[1])
print(round(float(score), 3)) 