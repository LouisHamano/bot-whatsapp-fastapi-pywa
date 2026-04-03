""" Conexión a la DB """
HOST = "localhost"
USER = "postgres"
PASSWORD = "95700909"
DATABASE = "db_carritos"
PORT = 5432
TABLE_USER = "users"
TABLE_CARRITOS = "carritos"

""" Intancias del bot """
PHONE_NUMBER_ID = "1042478298942056"
ACCESS_TOKEN = "EAARnWBMKqlIBREBDNEtjI5ZAmfmZBTa7UwxEgd2rdNh2yeeZAP5zPxkiGLyeQsPk2h5sniDkIImwrCYLqDemi0ZC5QXV5hJjoc7IAdi37wCJHRZBSXwUeUwg9cNW9BbqOi5dTNHZCidHNUpNxYrQgglWsQFjwL2kGeBxZACsTT3gNCO703yS6XMPoBRfgZDZD"
VERIFY_TOKEN = "Test_Token_Carritos369"
APP_SECRET = "10a4fffa020a4f4d7327c94c7b616844"

""" Configuraciones """
LOG_FILE = "app.log"

""" Iniciar bot """
# • uvicorn main:app --reload --port 8000
# → uvicorn	ejecutar el servidor
# → main	archivo main.py
# → app	variable donde está tu aplicación FastAPI
# • --reload	reiniciar el servidor cuando cambie el código
# • --port 8000	puerto donde correrá

# Instalar llama3: https://ollama.com/download/windows
# Comando: ollama run llama3

""" Comandos simples """
# • ngrok http 8000