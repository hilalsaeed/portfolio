# Overview

This is a Flask-based personal portfolio website for Hilal Saeed, a Network Professional with 5+ years of experience. The site showcases professional expertise in enterprise and service provider environments, specializing in routing protocols (OSPF/BGP), switching, MPLS, L2VPN (Carrier Ethernet), and transport technologies (DWDM/OTN). The portfolio includes sections for personal information, skills, education, and a technical blog featuring network engineering insights.

# Recent Changes

- Updated About Me section with comprehensive professional biography covering 5+ years network engineering experience, technical specializations (OSPF, BGP, MPLS, L2VPN, DWDM/OTN), career achievements at HCLTech/Infosys/Capgemini, and awards including Best Engineer and KCS Champ
- Enhanced card shadow effects across entire website - increased default shadow depth for better visual prominence without hovering
- Optimized hero section positioning by shifting content upward and removing excess spacing between elements for more compact layout
- Implemented new circular logo in navbar with additional "TPJ" clickable text for enhanced branding and navigation
- Enhanced TPJ text styling with bold white color (stays white in both themes), increased font weight (900), and improved typography
- Added background blur effect to About Me section for improved text readability against network animation background

# User Preferences

Preferred communication style: Simple, everyday language.

# Notes for Future Reference

- User dismissed GitHub integration setup - if GitHub upload is needed again, use manual Git commands with personal access token stored as secret

# System Architecture

## Frontend Architecture
- **Template Engine**: Jinja2 templates with Flask's built-in template system
- **CSS Framework**: Bootstrap 5 for responsive design and component styling
- **JavaScript**: Vanilla JavaScript for interactive features (navbar, smooth scrolling, animations)
- **Animations**: Animate.css library for entrance animations and visual effects
- **Icons**: Font Awesome for iconography throughout the site
- **Fonts**: Google Fonts (Poppins family) for typography

## Backend Architecture
- **Web Framework**: Flask (Python) with a simple MVC pattern
- **Routing Strategy**: Single routes.py file containing all URL endpoints
- **Application Structure**: Modular design with separate app.py for Flask app initialization
- **Session Management**: Flask sessions with configurable secret key via environment variables
- **Development Configuration**: Debug mode enabled with logging for development environment

## Data Storage
- **Static Data**: Blog posts are currently hardcoded in the routes.py file as sample data
- **No Database**: Currently operates without a persistent database - content is statically defined
- **Future Database Ready**: Architecture supports easy migration to database storage for blog posts and dynamic content

## Template Structure
- **Base Template**: Single base.html template with consistent navigation and layout
- **Page Templates**: Dedicated templates for index.html (main portfolio) and blog.html (blog listing)
- **Responsive Design**: Mobile-first approach using Bootstrap's grid system
- **SEO Optimization**: Proper meta tags and structured HTML for search engine optimization

# External Dependencies

## Frontend Libraries
- **Bootstrap 5**: CSS framework for responsive design and UI components
- **Font Awesome 6.4.0**: Icon library for visual elements
- **Animate.css 4.1.1**: CSS animation library for page transitions and effects
- **Google Fonts**: Poppins font family for consistent typography

## Backend Dependencies
- **Flask**: Python web framework for application logic and routing
- **Python Standard Library**: os and logging modules for environment configuration and debugging

## Image Assets
- **Pixabay**: External image hosting for blog post thumbnails and profile images
- **Stock Images**: Using royalty-free images for visual content throughout the site

## Development Tools
- **Environment Variables**: SESSION_SECRET for secure session management
- **Logging**: Python logging module configured for development debugging
- **Development Server**: Flask's built-in development server with debug mode