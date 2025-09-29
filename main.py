#!/usr/bin/env python3
"""
PyGhost Library - Comprehensive Usage Example

This file demonstrates the complete PyGhost library functionality including:
- Posts management (create, update, publish)
- Pages management (static content)
- Tiers management (subscription pricing)
- Newsletters management (email configuration)
- Offers management (discount codes)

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


def demo_pages(client):
    """Demonstrate Pages functionality"""
    try:
        # Create a sample page
        sample_page = client.pages.create(
            title="PyGhost Demo Page",
            html="<h1>Welcome to PyGhost</h1><p>This page was created using the PyGhost Python library.</p>",
            slug="pyghost-demo",
            meta_title="PyGhost Demo - Automated Page Creation",
            meta_description="A demonstration of automated page creation with PyGhost"
        )
        print(f"✅ Created demo page: '{sample_page['title']}'")
        
        # List pages
        pages = client.pages.list(limit=3)
        print(f"📄 Found {len(pages.get('pages', []))} pages on your site")
        
    except Exception as e:
        print(f"⚠️  Pages demo skipped: {e}")


def demo_tiers(client):
    """Demonstrate Tiers functionality"""
    try:
        # List existing tiers first
        existing_tiers = client.tiers.list()
        print(f"💳 Found {len(existing_tiers.get('tiers', []))} existing tiers")
        
        # Create a sample tier (only if we don't have too many)
        if len(existing_tiers.get('tiers', [])) < 5:
            demo_tier = client.tiers.create(
                name="PyGhost Demo Tier",
                description="A sample tier created by PyGhost for demonstration",
                monthly_price=999,  # $9.99
                yearly_price=9999,  # $99.99 (save ~17%)
                currency="usd",
                benefits=[
                    "Access to PyGhost tutorials",
                    "Python automation examples",
                    "Community support"
                ]
            )
            print(f"✅ Created demo tier: '{demo_tier['name']}' (${demo_tier['monthly_price']/100:.2f}/month)")
        else:
            print("⚠️  Skipped tier creation (5+ tiers already exist)")
            
    except Exception as e:
        print(f"⚠️  Tiers demo skipped: {e}")


def demo_newsletters(client):
    """Demonstrate Newsletters functionality"""
    try:
        # List existing newsletters
        newsletters = client.newsletters.list()
        print(f"📧 Found {len(newsletters.get('newsletters', []))} newsletters configured")
        
        # Get the default newsletter and show its configuration
        default_newsletter = client.newsletters.get_default_newsletter()
        if default_newsletter:
            print(f"📧 Default newsletter: '{default_newsletter['name']}'")
            print(f"   Font: {default_newsletter.get('title_font_category', 'sans_serif')} titles")
            print(f"   Auto-subscribe: {'Yes' if default_newsletter.get('subscribe_on_signup', True) else 'No'}")
        
    except Exception as e:
        print(f"⚠️  Newsletters demo skipped: {e}")


def demo_offers(client):
    """Demonstrate Offers functionality"""
    try:
        # List existing offers
        offers = client.offers.list()
        existing_offers = offers.get('offers', [])
        print(f"🎫 Found {len(existing_offers)} existing offers")
        
        # Get available tiers for creating an offer
        tiers = client.tiers.list()
        available_tiers = tiers.get('tiers', [])
        
        if available_tiers and len(existing_offers) < 3:
            # Create a sample offer using the first available tier
            target_tier = available_tiers[0]
            
            demo_offer = client.offers.create(
                name="PyGhost Demo Offer",
                code="PYGHOST10",
                display_title="10% Off PyGhost Demo",
                display_description="Special discount for PyGhost library demonstration",
                type="percent",
                amount=10,  # 10% discount
                duration="once",
                tier_id=target_tier['id'],
                cadence="month"
            )
            print(f"✅ Created demo offer: '{demo_offer['code']}' (10% off)")
            
            # Calculate discount example
            calculation = client.offers.calculate_discount(demo_offer, 1999)  # $19.99
            print(f"💰 Discount calculation: ${calculation['original_price']/100:.2f} → ${calculation['final_price']/100:.2f}")
        else:
            if not available_tiers:
                print("⚠️  Skipped offer creation (no tiers available)")
            else:
                print("⚠️  Skipped offer creation (3+ offers already exist)")
            
        # Show offer statistics if any exist
        if existing_offers:
            active_offers = [o for o in existing_offers if o.get('status') == 'active']
            percent_offers = [o for o in existing_offers if o.get('type') == 'percent']
            print(f"📊 Offers: {len(active_offers)} active, {len(percent_offers)} percentage discounts")
            
    except Exception as e:
        print(f"⚠️  Offers demo skipped: {e}")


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
        
        # Demonstrate Pages functionality
        print("\n📄 Demonstrating Pages functionality...")
        demo_pages(client)
        
        # Demonstrate Tiers functionality
        print("\n💳 Demonstrating Tiers functionality...")
        demo_tiers(client)
        
        # Demonstrate Newsletters functionality
        print("\n📧 Demonstrating Newsletters functionality...")
        demo_newsletters(client)
        
        # Demonstrate Offers functionality
        print("\n🎫 Demonstrating Offers functionality...")
        demo_offers(client)
        
        print("\n🎉 Complete PyGhost demonstration finished successfully!")
        print("\n💡 What you can do next:")
        print("   • Check out the examples/ directory for detailed module examples")
        print("   • Read the README.md for complete API documentation")
        print("   • Use PyGhost to automate your Ghost content management")
        print(f"   • Visit your Ghost admin to see all the created content")
        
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
