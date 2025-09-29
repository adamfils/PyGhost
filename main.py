#!/usr/bin/env python3
"""
PyGhost Library - Main Usage Example

This file demonstrates how to use the PyGhost library for interacting with Ghost Admin API.
Replace the configuration values with your actual Ghost site details.
"""

import json
import os
from datetime import datetime

from pyghost import GhostClient
from pyghost.exceptions import GhostAPIError, AuthenticationError, ValidationError


def create_sample_lexical_content(text: str) -> str:
    """Create a simple Lexical JSON content structure"""
    return json.dumps({
        "root": {
            "children": [
                {
                    "children": [
                        {
                            "detail": 0,
                            "format": 0,
                            "mode": "normal",
                            "style": "",
                            "text": text,
                            "type": "extended-text",
                            "version": 1
                        }
                    ],
                    "direction": "ltr",
                    "format": "",
                    "indent": 0,
                    "type": "paragraph",
                    "version": 1
                }
            ],
            "direction": "ltr",
            "format": "",
            "indent": 0,
            "type": "root",
            "version": 1
        }
    })


def main():
    """Main demonstration function"""
    
    # Configuration - REPLACE THESE WITH YOUR ACTUAL VALUES
    SITE_URL = os.getenv("GHOST_SITE_URL", "https://your-site.ghost.io")
    API_KEY = os.getenv("GHOST_API_KEY", "your_key_id:your_secret_hex")
    
    if SITE_URL == "https://your-site.ghost.io" or API_KEY == "your_key_id:your_secret_hex":
        print("⚠️  Please configure your Ghost site URL and API key!")
        print("   You can either:")
        print("   1. Edit this file and replace the configuration values")
        print("   2. Set environment variables:")
        print("      export GHOST_SITE_URL='https://your-site.ghost.io'")
        print("      export GHOST_API_KEY='your_key_id:your_secret_hex'")
        print()
        print("   To get your API key:")
        print("   1. Go to your Ghost Admin panel")
        print("   2. Navigate to Settings → Integrations")
        print("   3. Create a new Custom Integration")
        print("   4. Copy the Admin API Key")
        return
    
    try:
        # Initialize the PyGhost client
        print("🚀 Initializing PyGhost client...")
        client = GhostClient(site_url=SITE_URL, admin_api_key=API_KEY)
        print("✅ PyGhost client initialized successfully!")
        
        # Test connection by listing existing posts
        print("\n📋 Testing connection by listing recent posts...")
        recent_posts = client.posts.list(limit=3, include="tags")
        posts = recent_posts.get('posts', [])
        
        if posts:
            print(f"✅ Found {len(posts)} recent posts:")
            for post in posts:
                status_emoji = {"published": "🟢", "draft": "🟡", "scheduled": "🟠"}.get(post['status'], "⚪")
                print(f"   {status_emoji} {post['title']} ({post['status']})")
        else:
            print("📝 No posts found - this might be a new Ghost site")
        
        # Create a sample post
        print("\n📝 Creating a sample post...")
        
        sample_content = create_sample_lexical_content(
            "Welcome to PyGhost! This post was created using the PyGhost Python library. "
            "PyGhost makes it easy to programmatically manage your Ghost content with a clean, "
            "intuitive API that handles authentication, error handling, and all the complex details for you."
        )
        
        new_post = client.posts.create(
            title=f"PyGhost Demo Post - {datetime.now().strftime('%Y-%m-%d %H:%M')}",
            content=sample_content,
            content_type="lexical",
            status="draft",  # Create as draft first
            tags=["pyghost", "demo", "python", "api"],
            excerpt="A demonstration post created with the PyGhost library",
            featured=False
        )
        
        print(f"✅ Created sample post: '{new_post['title']}'")
        print(f"   Post ID: {new_post['id']}")
        print(f"   Status: {new_post['status']}")
        
        # Update the post
        print("\n✏️ Updating the post...")
        
        updated_content = create_sample_lexical_content(
            "This post has been updated! PyGhost makes it simple to modify your content. "
            "You can update titles, content, tags, status, and any other post properties with ease."
        )
        
        updated_post = client.posts.update(
            post_id=new_post['id'],
            updated_at=new_post['updated_at'],
            content=updated_content,
            tags=["pyghost", "demo", "python", "api", "updated"]
        )
        
        print(f"✅ Updated post with new content and tags")
        
        # Publish the post
        print("\n🚀 Publishing the post...")
        
        published_post = client.posts.publish(
            post_id=updated_post['id'],
            updated_at=updated_post['updated_at']
        )
        
        print(f"✅ Published post: '{published_post['title']}'")
        if 'url' in published_post:
            print(f"   View at: {published_post['url']}")
        
        # Demonstrate error handling
        print("\n🛡️ Demonstrating error handling...")
        
        try:
            # Try to get a non-existent post
            client.posts.get("non-existent-id")
        except ValidationError as e:
            print(f"✅ Correctly caught ValidationError: {e}")
        except GhostAPIError as e:
            print(f"✅ Correctly caught API error: {e}")
        
        print("\n🎉 PyGhost demonstration completed successfully!")
        print("\n💡 What you can do next:")
        print("   • Check out the examples/ directory for more advanced usage")
        print("   • Read the README.md for complete API documentation")
        print("   • Explore other Ghost API endpoints (coming soon!)")
        print(f"   • Visit your Ghost admin to see the created post")
        
    except AuthenticationError as e:
        print(f"❌ Authentication failed: {e}")
        print("   Please check your site URL and API key")
        
    except GhostAPIError as e:
        print(f"❌ Ghost API error: {e}")
        print("   Please check your Ghost site configuration")
        
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        print("   Please check your configuration and network connection")


if __name__ == "__main__":
    main()
