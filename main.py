#!/usr/bin/env python3
"""
PyGhost Library - Comprehensive Usage Example

This file demonstrates the complete PyGhost library functionality including:
- Posts management (create, update, publish)
- Pages management (static content)
- Tiers management (subscription pricing)
- Newsletters management (email configuration)
- Offers management (discount codes)
- Members management (subscribers and customers)
- Users management (site staff and authors)
- Images management (file uploads and media)
- Themes management (theme upload and activation)
- Webhooks management (event-driven integrations)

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


def demo_members(client):
    """Demonstrate Members functionality"""
    try:
        # List existing members
        members_response = client.members.list(limit=5)
        existing_members = members_response.get('members', [])
        print(f"👥 Found {len(existing_members)} members on your site")
        
        # Create a sample member (if we don't have too many)
        if len(existing_members) < 10:
            demo_member = client.members.create(
                email=f"demo-member-{datetime.now().strftime('%Y%m%d-%H%M%S')}@example.com",
                name="PyGhost Demo Member",
                note="Created by PyGhost library demonstration",
                labels=["demo", "pyghost"]
            )
            print(f"✅ Created demo member: '{demo_member['name']}' ({demo_member['email']})")
            
            # Add another label to the member
            updated_member = client.members.add_label(demo_member['id'], "python")
            print(f"🏷️  Added 'python' label to member")
            
        else:
            print("⚠️  Skipped member creation (10+ members already exist)")
        
        # Show member statistics
        free_members = client.members.get_free_members()
        paid_members = client.members.get_paid_members()
        print(f"📊 Members: {len(free_members)} free, {len(paid_members)} paid")
        
        # Show members by label if any exist
        if existing_members:
            first_member = existing_members[0]
            member_labels = first_member.get('labels', [])
            if member_labels:
                label_name = member_labels[0]['name']
                labeled_members = client.members.get_members_by_label(label_name)
                print(f"🏷️  Found {len(labeled_members)} members with label '{label_name}'")
                
    except Exception as e:
        print(f"⚠️  Members demo skipped: {e}")


def demo_users(client):
    """Demonstrate Users functionality"""
    try:
        # List existing users
        users_response = client.users.list()
        existing_users = users_response.get('users', [])
        print(f"👤 Found {len(existing_users)} users (site staff)")
        
        # Show user roles
        if existing_users:
            role_counts = {}
            for user in existing_users:
                roles = user.get('roles', [])
                for role in roles:
                    role_name = role.get('name', 'Unknown')
                    role_counts[role_name] = role_counts.get(role_name, 0) + 1
            
            print("📋 User roles:")
            for role, count in role_counts.items():
                print(f"   {role}: {count} user(s)")
        
        # Update current user profile (safe operation)
        if existing_users:
            current_user = existing_users[0]  # Assume first user is current user
            try:
                updated_user = client.users.update(
                    user_id=current_user['id'],
                    bio="Updated via PyGhost library demonstration"
                )
                print(f"✅ Updated user profile: '{updated_user['name']}'")
            except Exception:
                print("⚠️  Skipped user update (insufficient permissions)")
        
        # Show active users
        active_users = client.users.get_active_users()
        print(f"✅ Active users: {len(active_users)}")
        
    except Exception as e:
        print(f"⚠️  Users demo skipped: {e}")


def demo_images(client):
    """Demonstrate Images functionality"""
    try:
        # Create a simple test image data (1x1 pixel PNG)
        import base64
        
        # Base64 encoded 1x1 transparent PNG
        png_data = base64.b64decode(
            'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChAI9jU8'
            'iBwAAAABJRU5ErkJggg=='
        )
        
        # Create a temporary file-like object
        from io import BytesIO
        image_file = BytesIO(png_data)
        image_file.name = f"pyghost-demo-{datetime.now().strftime('%Y%m%d-%H%M%S')}.png"
        
        # Upload the image
        uploaded_image = client.images.upload_from_file(image_file)
        print(f"✅ Uploaded demo image: {uploaded_image['url']}")
        
        # Show supported formats
        supported_formats = client.images.get_supported_formats()
        print(f"📁 Supported image formats: {', '.join(supported_formats)}")
        
        # Validate image format
        is_valid = client.images.validate_image_format("test.jpg")
        print(f"🔍 JPG format validation: {'✅ Valid' if is_valid else '❌ Invalid'}")
        
    except Exception as e:
        print(f"⚠️  Images demo skipped: {e}")
        print("   Note: Images module requires file upload capabilities")


def demo_themes(client):
    """Demonstrate Themes functionality"""
    try:
        # Show supported theme formats
        supported_formats = client.themes.get_supported_formats()
        print(f"🎨 Supported theme formats: {', '.join(supported_formats)}")
        
        # Create a minimal demo theme ZIP in memory
        import zipfile
        from io import BytesIO
        
        # Create a simple package.json for the demo theme
        package_json = {
            "name": "pyghost-demo-theme",
            "description": "A minimal demo theme created by PyGhost",
            "version": "1.0.0",
            "engines": {
                "ghost": ">=5.0.0"
            },
            "keywords": ["ghost-theme", "demo", "pyghost"],
            "config": {
                "posts_per_page": 5
            }
        }
        
        # Create a minimal index.hbs template
        index_template = """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>{{meta_title}}</title>
    <meta name="description" content="{{meta_description}}">
    {{ghost_head}}
</head>
<body>
    <h1>PyGhost Demo Theme</h1>
    <p>This is a minimal theme created by the PyGhost library for demonstration purposes.</p>
    {{#foreach posts}}
        <article>
            <h2><a href="{{url}}">{{title}}</a></h2>
            <p>{{excerpt}}</p>
        </article>
    {{/foreach}}
    {{ghost_foot}}
</body>
</html>"""
        
        # Create ZIP file in memory
        theme_zip = BytesIO()
        with zipfile.ZipFile(theme_zip, 'w', zipfile.ZIP_DEFLATED) as zf:
            zf.writestr('package.json', json.dumps(package_json, indent=2))
            zf.writestr('index.hbs', index_template)
        
        theme_zip.seek(0)
        theme_zip.name = f"pyghost-demo-theme-{datetime.now().strftime('%Y%m%d-%H%M%S')}.zip"
        
        # Validate theme structure
        validation = client.themes.validate_theme_structure_from_file_object(theme_zip)
        print(f"🔍 Theme validation: {'✅ Valid' if validation['valid'] else '❌ Invalid'}")
        print(f"   Templates found: {len(validation.get('templates', []))}")
        
        # Get theme info
        theme_zip.seek(0)  # Reset file pointer
        theme_info = client.themes.get_theme_info_from_file_object(theme_zip)
        print(f"📋 Theme info: {theme_info['name']} v{theme_info['version']}")
        print(f"   Description: {theme_info['description']}")
        
        # Note: We don't actually upload the theme to avoid cluttering the Ghost site
        print("📝 Note: Theme upload skipped to avoid cluttering your Ghost site")
        print("   Use client.themes.upload_from_file_object(theme_zip) to upload")
        
    except Exception as e:
        print(f"⚠️  Themes demo skipped: {e}")
        print("   Note: Themes module requires ZIP file handling capabilities")


def demo_webhooks(client):
    """Demonstrate Webhooks functionality"""
    try:
        # List existing webhooks
        webhooks_response = client.webhooks.list()
        existing_webhooks = webhooks_response.get('webhooks', [])
        print(f"🔗 Found {len(existing_webhooks)} existing webhooks")
        
        # Show available webhook events
        available_events = client.webhooks.get_webhook_events()
        print(f"📋 Available webhook events: {len(available_events)}")
        print(f"   Sample events: {', '.join(available_events[:5])}")
        
        # Validate webhook events
        test_events = ["post.published", "member.added", "invalid.event"]
        for event in test_events:
            is_valid = client.webhooks.validate_webhook_event(event)
            status = "✅ Valid" if is_valid else "❌ Invalid"
            print(f"   {event}: {status}")
        
        # Create a demo webhook (if we don't have too many)
        if len(existing_webhooks) < 5:
            demo_webhook = client.webhooks.create(
                event="post.published",
                target_url="https://httpbin.org/post",  # Safe test endpoint
                name=f"PyGhost Demo Webhook - {datetime.now().strftime('%Y%m%d-%H%M%S')}",
                secret="demo-secret-key"
            )
            print(f"✅ Created demo webhook: '{demo_webhook['name']}'")
            print(f"   Event: {demo_webhook['event']}")
            print(f"   Target: {demo_webhook['target_url']}")
            
            # Update the webhook
            updated_webhook = client.webhooks.update(
                webhook_id=demo_webhook['id'],
                name=f"{demo_webhook['name']} (Updated)"
            )
            print(f"✏️  Updated webhook name")
            
            # Get webhook statistics
            stats = client.webhooks.get_webhook_statistics()
            print(f"📊 Webhook stats: {stats['total']} total, {stats['active']} active")
            
            # Clean up - delete the demo webhook
            success = client.webhooks.delete(demo_webhook['id'])
            if success:
                print(f"🗑️  Cleaned up demo webhook")
        else:
            print("⚠️  Skipped webhook creation (5+ webhooks already exist)")
        
        # Show webhooks by event type if any exist
        if existing_webhooks:
            post_webhooks = client.webhooks.get_webhooks_by_event("post.published")
            member_webhooks = client.webhooks.get_webhooks_by_event("member.added")
            print(f"📈 Event distribution: {len(post_webhooks)} post events, {len(member_webhooks)} member events")
            
            # Show active webhooks
            active_webhooks = client.webhooks.get_active_webhooks()
            print(f"✅ Active webhooks: {len(active_webhooks)}")
        
    except Exception as e:
        print(f"⚠️  Webhooks demo skipped: {e}")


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
        
        # Demonstrate Members functionality
        print("\n👥 Demonstrating Members functionality...")
        demo_members(client)
        
        # Demonstrate Users functionality
        print("\n👤 Demonstrating Users functionality...")
        demo_users(client)
        
        # Demonstrate Images functionality
        print("\n📷 Demonstrating Images functionality...")
        demo_images(client)
        
        # Demonstrate Themes functionality
        print("\n🎨 Demonstrating Themes functionality...")
        demo_themes(client)
        
        # Demonstrate Webhooks functionality
        print("\n🔗 Demonstrating Webhooks functionality...")
        demo_webhooks(client)
        
        print("\n🎉 Complete PyGhost demonstration finished successfully!")
        print("\n💡 What you can do next:")
        print("   • Check out the examples/ directory for detailed module examples")
        print("   • Read the README.md for complete API documentation")
        print("   • Use PyGhost to automate your Ghost content management")
        print("   • Visit your Ghost admin to see all the created content")
        print("   • Explore Members management for subscriber engagement")
        print("   • Manage Users and site staff with role-based permissions")
        print("   • Upload and manage Images for your content")
        print("   • Upload and activate Themes to customize your site appearance")
        print("   • Set up Webhooks for real-time integrations and automation")
        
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
