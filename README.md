# vectorial-database-from-csv-API

This project is an api that converts a csv in a vectorial database file

# Endpoints

POST /generate-vectorial-database

Body

    FormData 
        file: file.csv

Default status: 200

**Functionality**

With 'file.csv' in hands, using OpenAI, we will transform the csv in a vectorial database with the process above:

