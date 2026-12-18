from database import db

if db is not None:
    print("MongoDB Connected Successfully!")
else:
    print("Connection Failed!")