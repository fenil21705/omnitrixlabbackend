---
title: Omnitrix Lab Backend
emoji: 🧬
colorFrom: green
colorTo: gray
sdk: docker
pinned: false
---

## Omnitrix Lab Backend

FastAPI backend powering the **Omnitrix Lab** project — a data-driven exploration of Ben 10 aliens using similarity analysis and machine learning concepts.

This service is designed to be lightweight, stateless, and frontend-friendly.

---

## Features

- Alien stats API
- Similarity search (top similar + most opposite)
- Multiple distance metrics:
  - Cosine
  - Euclidean
  - Manhattan
- Extensible design for:
  - Clustering
  - 2D projections / embeddings

---

## API Endpoints

- `/aliens`  
  Returns all aliens with stats, image URLs, and abilities

- `/similarity`  
  Computes top similar and opposite aliens  
  Supports distance metrics and configurable `top_k`

- `/clustering`  
  Groups aliens based on selected features *(optional / extensible)*

- `/projection`  
  Generates 2D projections for visualization *(optional / extensible)*

---

## Tech Stack

- FastAPI  
- Pandas / NumPy  
- scikit-learn  
- Docker  

---

## Health & Usage

Once running:

- `/docs` → Interactive Swagger UI  
- `/aliens` → Alien dataset API  
- `/similarity` → Shows top similar aliens based on features selected
-  `/clustering` → Clusters the aliens into groups based on features
-  `/projection` → Shows PCA of aliens in mapped in a 2d space

---

## Dataset Credits

Alien data and statistics are sourced from:

👉 https://www.superherodb.com/

All credit for the original data belongs to the respective source.
This project uses the data strictly for educational and experimental purposes.

---

## Concept

*What if the Omnitrix was real — and powered by data?*

Omnitrix Lab explores that idea by applying similarity metrics and ML techniques to fictional alien abilities.
