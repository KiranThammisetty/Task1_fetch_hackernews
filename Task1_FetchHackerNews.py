
import requests
import json
from datetime import datetime

def fetch_hackernews_data(num_stories=30):
    base_url = "https://hacker-news.firebaseio.com/v0"
    
    try:
        # Get top story IDs
        print("Fetching top story IDs from HackerNews...")
        top_stories_url = f"{base_url}/topstories.json"
        response = requests.get(top_stories_url, timeout=10)
        response.raise_for_status()
        story_ids = response.json()[:num_stories]
        
        stories = []
        print(f"Fetching {len(story_ids)} stories...")
        
        # Fetch details for each story
        for idx, story_id in enumerate(story_ids):
            story_url = f"{base_url}/item/{story_id}.json"
            response = requests.get(story_url, timeout=10)
            response.raise_for_status()
            story = response.json()
            
            if story:
                # Keep relevant fields
                story_data = {
                    'id': story.get('id'),
                    'title': story.get('title'),
                    'url': story.get('url'),
                    'score': story.get('score', 0),
                    'descendants': story.get('descendants', 0),
                    'by': story.get('by', 'Unknown'),
                    'time': story.get('time'),
                    'type': story.get('type')
                }
                stories.append(story_data)
            
            if (idx + 1) % 10 == 0:
                print(f"✓ Fetched {idx + 1}/{len(story_ids)} stories...")
        
        print(f"Successfully fetched {len(stories)} stories!")
        return stories
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from API: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

def save_to_json(data, filename="hackernews_data.json"):
    """
    Save fetched data to JSON file
    
    Args:
        data (list): List of story dictionaries
        filename (str): Output JSON filename
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        file_size = len(json.dumps(data))
        print(f"\n✓ Data saved to '{filename}'")
        print(f"  - Total records: {len(data)}")
        print(f"  - File size: {file_size / 1024:.2f} KB")
        return True
    
    except IOError as e:
        print(f"Error saving to file: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error while saving: {e}")
        return False

def main():
    """Main execution function"""
    print("="*60)
    print("TASK 1: FETCH HACKERNEWS DATA AND SAVE AS JSON")
    print("="*60)
    
    # Configuration
    num_stories = 30
    output_file = "hackernews_data.json"
    
    # Fetch data
    stories = fetch_hackernews_data(num_stories=num_stories)
    
    # Save to JSON
    if stories:
        save_to_json(stories, output_file)
        print("\n" + "="*60)
        print("Task 1 completed successfully!")
        print("="*60)
    else:
        print("Failed to fetch data from HackerNews")

if __name__ == "__main__":
    main()
