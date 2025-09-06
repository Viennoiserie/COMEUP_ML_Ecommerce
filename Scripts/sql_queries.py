import os
import psycopg2

# region : Connexion PostgreSQL

PG_USER = "postgres"
PG_PASSWORD = "1309"

PG_HOST = "localhost"
PG_PORT = "5432"

PG_DB = "Sales_Data"  

# endregion

def run_queries():

    with psycopg2.connect(dbname=PG_DB,
                          user=PG_USER,
                          password=PG_PASSWORD,

                          host=PG_HOST,
                          port=PG_PORT) as conn:
        
        cursor = conn.cursor()

        # region : Query 1

        print("\n 1. Nombre total de commandes : ")

        cursor.execute("""
                         SELECT COUNT(DISTINCT order_id) AS total_commandes
                         FROM sales;
                       """)
        
        print(cursor.fetchone()[0])

        # endregion

        # region : Query 2

        print("\n 2. Chiffre d'affaires total : ")

        cursor.execute("""
                         SELECT ROUND(SUM(quantity_ordered * price_each)::numeric, 2) AS chiffre_affaires
                         FROM sales;
                       """)
        
        print(f"{cursor.fetchone()[0]} €")

        # endregion

        # region : Query 3

        print("\n 3. Produit le plus vendu (en quantité) : ")

        cursor.execute("""
                         SELECT product, SUM(quantity_ordered) AS total_vendu
                         FROM sales
                         GROUP BY product
                         ORDER BY total_vendu DESC
                         LIMIT 1;
                      """)
        
        result = cursor.fetchone()
        print(f"{result[0]} → {result[1]} unités vendues")

        # endregion

        # region : Query 4

        print("\n 4. Nombre de produits distincts vendus : ")

        cursor.execute("""
                         SELECT COUNT(DISTINCT product) AS nb_produits_distincts
                         FROM sales;
                       """)
        
        print(cursor.fetchone()[0])

        # endregion

if __name__ == "__main__":
    run_queries()
    print("\n")
