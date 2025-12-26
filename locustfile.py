"""Script Locust pour les tests de charge"""
from locust import HttpUser, task, between
import random


class ItemsAPIUser(HttpUser):
    """Utilisateur complet - Opérations CRUD"""
    
    wait_time = between(1, 3)
    item_ids = []

    def on_start(self):
        """Créer des items initiaux"""
        for i in range(3):
            response = self.client.post("/items/", json={
                "nom": f"Initial Item {i}",
                "prix": round(random.uniform(10, 100), 2)
            })
            if response.status_code == 201:
                data = response.json()
                self.item_ids.append(data["id"])

    @task(5)
    def list_items(self):
        """Lister tous les items"""
        self.client.get("/items/")

    @task(3)
    def get_item(self):
        """Récupérer un item spécifique"""
        if self.item_ids:
            item_id = random.choice(self.item_ids)
            self.client.get(f"/items/{item_id}", name="/items/{id}")

    @task(2)
    def create_item(self):
        """Créer un nouvel item"""
        response = self.client.post("/items/", json={
            "nom": f"Item {random.randint(1, 10000)}",
            "prix": round(random.uniform(10, 1000), 2)
        })
        if response.status_code == 201:
            data = response.json()
            self.item_ids.append(data["id"])

    @task(1)
    def update_item(self):
        """Mettre à jour un item"""
        if self.item_ids:
            item_id = random.choice(self.item_ids)
            self.client.put(f"/items/{item_id}", json={
                "nom": f"Updated {random.randint(1, 10000)}",
                "prix": round(random.uniform(10, 1000), 2)
            }, name="/items/{id}")

    @task(1)
    def delete_item(self):
        """Supprimer un item"""
        if len(self.item_ids) > 10:
            item_id = self.item_ids.pop()
            self.client.delete(f"/items/{item_id}", name="/items/{id}")
