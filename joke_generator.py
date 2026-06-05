import requests
import json
from typing import Optional, Dict, Any

class JokeGenerator:
    """
    A random joke generator that uses external APIs to fetch jokes.
    Supports multiple joke APIs for variety.
    """
    
    # Available joke APIs
    JOKE_APIS = {
        'official': 'https://official-joke-api.appspot.com/random_joke',
        'jokes': 'https://v2.jokeapi.dev/joke/Any',
        'useless': 'https://uselessfacts.jsarchive.com/random.json'
    }
    
    def __init__(self, timeout: int = 5):
        """
        Initialize the JokeGenerator.
        
        Args:
            timeout (int): Request timeout in seconds
        """
        self.timeout = timeout
    
    def get_joke_from_official_api(self) -> Optional[Dict[str, Any]]:
        """
        Fetch a joke from the Official Joke API.
        
        Returns:
            Dict with 'setup' and 'punchline' keys, or None if request fails
        """
        try:
            response = requests.get(
                self.JOKE_APIS['official'],
                timeout=self.timeout
            )
            response.raise_for_status()
            data = response.json()
            return {
                'type': 'General',
                'setup': data.get('setup', ''),
                'punchline': data.get('punchline', ''),
                'source': 'Official Joke API'
            }
        except requests.exceptions.RequestException as e:
            print(f"Error fetching from Official Joke API: {e}")
            return None
    
    def get_joke_from_jokeapi(self) -> Optional[Dict[str, Any]]:
        """
        Fetch a joke from JokeAPI.dev.
        Supports multiple categories: General, Programming, Knock-knock, etc.
        
        Returns:
            Dict with joke information, or None if request fails
        """
        try:
            response = requests.get(
                self.JOKE_APIS['jokes'],
                timeout=self.timeout
            )
            response.raise_for_status()
            data = response.json()
            
            if data.get('type') == 'twopart':
                return {
                    'type': data.get('category', 'General'),
                    'setup': data.get('setup', ''),
                    'punchline': data.get('delivery', ''),
                    'source': 'JokeAPI.dev'
                }
            else:
                return {
                    'type': data.get('category', 'General'),
                    'joke': data.get('joke', ''),
                    'source': 'JokeAPI.dev'
                }
        except requests.exceptions.RequestException as e:
            print(f"Error fetching from JokeAPI: {e}")
            return None
    
    def get_random_joke(self) -> Optional[Dict[str, Any]]:
        """
        Fetch a random joke from a random API source.
        
        Returns:
            Dict with joke information, or None if all requests fail
        """
        apis = [
            self.get_joke_from_official_api,
            self.get_joke_from_jokeapi
        ]
        
        import random
        random.shuffle(apis)
        
        for api_func in apis:
            joke = api_func()
            if joke:
                return joke
        
        return None
    
    def display_joke(self, joke: Optional[Dict[str, Any]]) -> None:
        """
        Display a joke in a formatted manner.
        
        Args:
            joke (Dict or None): Joke data to display
        """
        if not joke:
            print("Could not fetch a joke. Please try again later.")
            return
        
        print("\n" + "="*60)
        print(f"Source: {joke.get('source', 'Unknown')}")
        print(f"Category: {joke.get('type', 'Unknown')}")
        print("="*60)
        
        if 'setup' in joke:
            print(f"\n{joke['setup']}\n")
            print(f"→ {joke['punchline']}\n")
        elif 'joke' in joke:
            print(f"\n{joke['joke']}\n")
        
        print("="*60 + "\n")


def main():
    """Main function to demonstrate the joke generator."""
    generator = JokeGenerator()
    
    print("🎭 Welcome to the Random Joke Generator! 🎭\n")
    
    while True:
        user_input = input("Get a joke? (yes/no): ").strip().lower()
        
        if user_input in ['yes', 'y']:
            joke = generator.get_random_joke()
            generator.display_joke(joke)
        elif user_input in ['no', 'n']:
            print("\nThanks for using the Joke Generator! Have a great day! 😄")
            break
        else:
            print("Please enter 'yes' or 'no'.")


if __name__ == '__main__':
    main()
