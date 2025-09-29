# PyGhost 🚀

A modern, modular Python wrapper for the Ghost Admin API. PyGhost makes it incredibly easy to interact with your Ghost CMS programmatically.

## Features ✨

- **Simple & Intuitive**: Easy-to-use API with clear method names
- **Modular Design**: Feature-based modules for better organization
- **Full Posts Support**: Create, read, update, delete, publish, schedule posts
- **Flexible Content**: Support for both Lexical JSON and HTML content
- **Tag & Author Management**: Easy handling of tags and authors
- **Robust Error Handling**: Comprehensive exception handling
- **JWT Authentication**: Secure token-based authentication
- **Type Hints**: Full typing support for better development experience

## Installation 📦

```bash
pip install -r requirements.txt
```

## Quick Start 🚀

```python
from pyghost import GhostClient

# Initialize the client
client = GhostClient(
    site_url="https://your-site.ghost.io",
    admin_api_key="your_admin_key:your_secret"
)

# Create a new post
post = client.posts.create(
    title="My First Post",
    content='{"root":{"children":[{"children":[{"detail":0,"format":0,"mode":"normal","style":"","text":"Hello, World!","type":"extended-text","version":1}],"direction":"ltr","format":"","indent":0,"type":"paragraph","version":1}],"direction":"ltr","format":"","indent":0,"type":"root","version":1}}',
    content_type="lexical",
    status="published",
    tags=["python", "ghost", "api"]
)

print(f"Created post: {post['title']} with ID: {post['id']}")
```

## Authentication 🔐

To use PyGhost, you need a Ghost Admin API key:

1. Go to your Ghost Admin panel
2. Navigate to **Settings** → **Integrations**
3. Create a new **Custom Integration**
4. Copy the **Admin API Key**

The API key format is: `key_id:secret_hex_string`

```python
client = GhostClient(
    site_url="https://your-ghost-site.com",
    admin_api_key="507f1f77bcf86cd799439011:3c5416c8b27c4e71ba2e1a2ac9c8f4d7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3"
)
```

## API Reference 📚

### Posts Module

#### Creating Posts

**Basic Post Creation:**
```python
# Create a draft post with Lexical content
post = client.posts.create(
    title="My New Post",
    content='{"root":{"children":[...]}}',  # Lexical JSON
    content_type="lexical"
)

# Create a post with HTML content
post = client.posts.create(
    title="HTML Post",
    content="<p>Hello, <strong>World!</strong></p>",
    content_type="html",
    status="published"
)
```

**Advanced Post Creation:**
```python
post = client.posts.create(
    title="Advanced Post",
    content="Post content here...",
    content_type="lexical",
    status="published",
    tags=["tutorial", "python"],
    authors=["author@example.com"],
    excerpt="This is a great post about PyGhost",
    featured=True,
    feature_image="https://example.com/image.jpg",
    meta_title="SEO Title",
    meta_description="SEO description"
)
```

#### Reading Posts

```python
# Get a specific post by ID
post = client.posts.get("post_id_here")

# Get a post by slug
post = client.posts.get_by_slug("my-post-slug")

# List all posts
posts = client.posts.list()

# List with filtering and pagination
posts = client.posts.list(
    limit=10,
    page=1,
    filter_="status:published",
    include="tags,authors",
    order="published_at desc"
)
```

#### Updating Posts

```python
# Get the current post to get updated_at timestamp
current_post = client.posts.get("post_id")

# Update the post
updated_post = client.posts.update(
    post_id="post_id",
    updated_at=current_post["updated_at"],
    title="New Title",
    content="Updated content...",
    tags=["updated", "post"]
)
```

#### Publishing & Scheduling

```python
# Publish a post immediately
client.posts.publish("post_id", updated_at)

# Schedule a post for later
from datetime import datetime, timedelta
future_date = datetime.now() + timedelta(days=1)
client.posts.schedule("post_id", updated_at, future_date)

# Unpublish a post (revert to draft)
client.posts.unpublish("post_id", updated_at)
```

#### Deleting Posts

```python
# Delete a post permanently
client.posts.delete("post_id")
```

## Working with Tags and Authors 🏷️

### Tags
```python
# Using tag names (will create tags if they don't exist)
post = client.posts.create(
    title="Tagged Post",
    tags=["python", "tutorial", "beginner"]
)

# Using tag objects for more control
post = client.posts.create(
    title="Tagged Post",
    tags=[
        {"name": "python", "description": "Python programming"},
        {"name": "#internal"}  # Hidden tag
    ]
)
```

### Authors
```python
# Using author emails
post = client.posts.create(
    title="Multi-Author Post",
    authors=["author1@example.com", "author2@example.com"]
)

# Using author IDs
post = client.posts.create(
    title="Post by ID",
    authors=[
        {"id": "author_id_1"},
        {"id": "author_id_2"}
    ]
)
```

## Error Handling 🛡️

PyGhost provides specific exception types for different error scenarios:

```python
from pyghost import GhostClient
from pyghost.exceptions import (
    GhostAPIError,
    AuthenticationError,
    ValidationError,
    NotFoundError,
    RateLimitError
)

try:
    client = GhostClient(site_url="...", admin_api_key="...")
    post = client.posts.create(title="Test Post")
    
except AuthenticationError as e:
    print(f"Authentication failed: {e}")
    
except ValidationError as e:
    print(f"Validation error: {e}")
    
except NotFoundError as e:
    print(f"Resource not found: {e}")
    
except RateLimitError as e:
    print(f"Rate limit exceeded: {e}")
    
except GhostAPIError as e:
    print(f"API error: {e}")
```

## Content Formats 📝

### Lexical JSON Format
Ghost's modern content format. You can create Lexical content programmatically:

```python
lexical_content = {
    "root": {
        "children": [
            {
                "children": [
                    {
                        "detail": 0,
                        "format": 0,
                        "mode": "normal",
                        "style": "",
                        "text": "Hello, World!",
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
}

post = client.posts.create(
    title="Lexical Post",
    content=json.dumps(lexical_content),
    content_type="lexical"
)
```

### HTML Format
For traditional HTML content:

```python
post = client.posts.create(
    title="HTML Post",
    content="<p>Hello, <strong>World!</strong></p>",
    content_type="html"
)
```

## Examples 💡

Check out the `examples/` directory for more comprehensive examples:

- **Basic Usage**: Simple post creation and management
- **Bulk Operations**: Working with multiple posts
- **Content Migration**: Importing content from other systems
- **Scheduling**: Automated post scheduling

## API Limitations ⚠️

- JWT tokens expire after 5 minutes (handled automatically)
- Rate limiting applies (usually 500 requests per hour)
- Some operations require specific permissions
- `updated_at` timestamp is required for updates to prevent conflicts

## Development 🔧

### Setting Up Development Environment

```bash
# Clone the repository
git clone <repository-url>
cd pyghost

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

### Running Tests

```bash
# Run tests (when available)
python -m pytest tests/

# Run with coverage
python -m pytest tests/ --cov=pyghost
```

## Contributing 🤝

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

## License 📄

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support 💬

- **Documentation**: [Ghost Admin API Docs](https://docs.ghost.org/admin-api/)
- **Issues**: [GitHub Issues](https://github.com/your-username/pyghost/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-username/pyghost/discussions)

## Roadmap 🗺️

- [ ] Pages API support
- [ ] Members API support
- [ ] Webhooks API support
- [ ] Image upload support
- [ ] Bulk operations optimization
- [ ] Async/await support
- [ ] CLI tool

---

Made with ❤️ for the Ghost community
