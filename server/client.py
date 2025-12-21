import json
import sys
import urllib.request
import urllib.error

def main():
    # Get input from command line or use default
    user_input = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "hello"
    
    url = "http://localhost:8000/agent/invoke"
    data = {
        "input": {
            "messages": [
                {"type": "human", "content": user_input}
            ]
        }
    }
    
    # Encode data to JSON and bytes
    json_data = json.dumps(data).encode('utf-8')
    
    req = urllib.request.Request(
        url, 
        data=json_data, 
        headers={'Content-Type': 'application/json'}
    )
    
    print(f"Sending input: '{user_input}'...")
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode('utf-8'))
            
            # Extract the response message
            messages = result.get("output", {}).get("messages", [])
            if messages:
                last_message = messages[-1]
                content = last_message.get("content", "")
                print(f"\nAgent Response:\n{content}")
            else:
                print("\nNo response content found.")
                print(result)
                
    except urllib.error.HTTPError as e:
        print(f"Error communicating with server: {e.code} {e.reason}")
        print(e.read().decode('utf-8'))
        if e.code == 500:
            print("Server error (500). Please ensure the server is running with valid environment variables.")
    except urllib.error.URLError as e:
        print(f"Failed to reach server: {e.reason}")
        print("Is the server running on http://localhost:8000?")

if __name__ == "__main__":
    main()
