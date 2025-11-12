from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/")  
def home():
    return "<h2>Welcome! Go to <a href='/users'>/users</a> to see users whose city starts with 'S'.</h2>"

@app.route("/users")
def get_users():
    url = "https://jsonplaceholder.typicode.com/users"

    try:
        response = requests.get(url)
        

        if response.status_code == 200:            
            users = response.json()

            if not users:  
                return jsonify({"message": "No users found."})

            output = []

    
            for user in users:
                city = user["address"]["city"]
                if city.startswith("S"):
                    user_info = {
                        "Name": user["name"],
                        "Username": user["username"],
                        "Email": user["email"],
                        "City": city
                    }
                    output.append(user_info)


            if not output:
                return jsonify({"message": "No users found with city starting with 'S'."})

            return jsonify(output)
        else:
        
            return jsonify({"error": f"API returned status code {response.status_code}."})

    except requests.exceptions.RequestException as e:

        return jsonify({"error": f"API request failed: {(e)}"})

if __name__ == "__main__":
    app.run(debug=True)
