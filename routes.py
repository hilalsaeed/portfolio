from flask import render_template, request, jsonify, session, redirect, url_for, flash
from flask_mail import Message
from app import app, mail
from datetime import datetime

@app.route('/')
def index():
    """Main portfolio page"""
    return render_template('index.html')

# Sample blog posts - in a real application, these would come from a database
blog_posts = [
    {
        'id': 1,
        'title': 'OSPF vs BGP: Choosing the Right Routing Protocol',
        'excerpt': 'Comprehensive comparison of OSPF and BGP routing protocols for enterprise and service provider networks.',
        'image': 'images/ospf-bgp-routing.jpg',  # Optional: thumbnail image for blog listing
        'content': '''
        <p>When designing network architectures, one of the most critical decisions is choosing the right routing protocol. OSPF (Open Shortest Path First) and BGP (Border Gateway Protocol) are two fundamental protocols that serve different purposes in modern networks.</p>
        
        <h3>OSPF: The Interior Gateway Protocol</h3>
        <p>OSPF is an interior gateway protocol (IGP) designed for routing within autonomous systems. It uses Dijkstra's algorithm to calculate the shortest path and builds a complete topology database of the network.</p>
        
        <h4>Key OSPF Features:</h4>
        <ul>
            <li>Link-state routing protocol</li>
            <li>Fast convergence times</li>
            <li>Support for VLSM and CIDR</li>
            <li>Area-based hierarchical design</li>
            <li>Load balancing across equal-cost paths</li>
        </ul>
        
        <h3>BGP: The Exterior Gateway Protocol</h3>
        <p>BGP is the protocol that makes the internet work. It's designed for routing between autonomous systems and uses path vector algorithm with policy-based routing decisions.</p>
        
        <h4>Key BGP Features:</h4>
        <ul>
            <li>Path vector routing protocol</li>
            <li>Policy-based routing decisions</li>
            <li>Support for route filtering and manipulation</li>
            <li>Prevents routing loops between autonomous systems</li>
            <li>Scalable for internet-size networks</li>
        </ul>
        
        <h3>When to Use Each Protocol</h3>
        <p><strong>Use OSPF when:</strong></p>
        <ul>
            <li>Routing within your organization's network</li>
            <li>You need fast convergence</li>
            <li>Network topology is relatively stable</li>
            <li>You want automatic route discovery</li>
        </ul>
        
        <p><strong>Use BGP when:</strong></p>
        <ul>
            <li>Connecting to internet service providers</li>
            <li>Implementing complex routing policies</li>
            <li>Multi-homed networks requiring redundancy</li>
            <li>Large-scale service provider environments</li>
        </ul>
        
        <h3>Conclusion</h3>
        <p>Both OSPF and BGP have their place in modern networks. OSPF excels at internal routing with its fast convergence and automatic topology discovery, while BGP provides the policy control and scalability needed for internet routing. Understanding when and how to use each protocol is essential for network engineers designing robust, scalable networks.</p>
        ''',
        'date': datetime(2025, 1, 15),
        'author': 'Hilal Saeed',
        'tags': ['OSPF', 'BGP', 'Routing']
    },
    {
        'id': 2,
        'title': 'DWDM and OTN Technologies Explained',
        'excerpt': 'Deep dive into Dense Wavelength Division Multiplexing and Optical Transport Networks for service providers.',
        'content': '''
        <p>In the world of optical communications, DWDM (Dense Wavelength Division Multiplexing) and OTN (Optical Transport Network) technologies form the backbone of modern high-capacity networks. These technologies enable service providers to deliver massive amounts of bandwidth efficiently and reliably.</p>
        
        <h3>Understanding DWDM Technology</h3>
        <p>DWDM technology multiplexes multiple optical signals onto a single fiber by using different wavelengths of light. This dramatically increases the capacity of optical fiber infrastructure.</p>
        
        <h4>DWDM Key Components:</h4>
        <ul>
            <li><strong>Transponders:</strong> Convert client signals to DWDM wavelengths</li>
            <li><strong>Multiplexers/Demultiplexers:</strong> Combine and separate wavelengths</li>
            <li><strong>Optical Amplifiers:</strong> Boost signal strength over long distances</li>
            <li><strong>Add/Drop Multiplexers:</strong> Enable wavelength insertion and extraction</li>
        </ul>
        
        <h3>OTN: The Digital Wrapper</h3>
        <p>OTN provides a standardized digital wrapper around client signals, offering enhanced monitoring, management, and protection capabilities.</p>
        
        <h4>OTN Hierarchy:</h4>
        <ul>
            <li><strong>OTU (Optical Transport Unit):</strong> Provides FEC and monitoring</li>
            <li><strong>ODU (Optical Data Unit):</strong> Enables multiplexing and switching</li>
            <li><strong>OPU (Optical Payload Unit):</strong> Carries client traffic</li>
        </ul>
        
        <h3>Benefits for Service Providers</h3>
        <p>The combination of DWDM and OTN technologies provides numerous advantages:</p>
        
        <h4>Increased Capacity:</h4>
        <ul>
            <li>Support for 80+ wavelengths per fiber</li>
            <li>Channel rates from 10G to 400G and beyond</li>
            <li>Theoretical capacity exceeding 30 Tbps per fiber</li>
        </ul>
        
        <h4>Enhanced Reliability:</h4>
        <ul>
            <li>Built-in forward error correction (FEC)</li>
            <li>Comprehensive performance monitoring</li>
            <li>Fast protection switching capabilities</li>
        </ul>
        
        <h3>Implementation Considerations</h3>
        <p>When deploying DWDM/OTN solutions, consider:</p>
        <ul>
            <li>Fiber quality and span characteristics</li>
            <li>Dispersion compensation requirements</li>
            <li>Network topology and protection schemes</li>
            <li>Client interface requirements</li>
            <li>Future capacity growth plans</li>
        </ul>
        
        <h3>Conclusion</h3>
        <p>DWDM and OTN technologies are essential for meeting the ever-growing bandwidth demands of modern networks. Their combination provides the capacity, reliability, and manageability required for next-generation optical transport networks.</p>
        ''',
        'date': datetime(2025, 1, 10),
        'author': 'Hilal Saeed',
        'tags': ['DWDM', 'OTN', 'Transport']
    },
    {
        'id': 3,
        'title': 'Carrier Ethernet Service Deployment Best Practices',
        'excerpt': 'Essential techniques for deploying and managing Carrier Ethernet services in enterprise environments.',
        'content': '''
        <p>Carrier Ethernet has become the de facto standard for enterprise connectivity, offering a perfect balance of performance, reliability, and cost-effectiveness. This guide covers best practices for successful Carrier Ethernet service deployment.</p>
        
        <h3>Understanding Carrier Ethernet Services</h3>
        <p>Carrier Ethernet services provide Layer 2 connectivity using Ethernet technology over service provider networks. The key service types include:</p>
        
        <h4>Service Types:</h4>
        <ul>
            <li><strong>E-Line (Point-to-Point):</strong> Dedicated connection between two locations</li>
            <li><strong>E-LAN (Multipoint-to-Multipoint):</strong> Shared connection among multiple sites</li>
            <li><strong>E-Tree (Root-and-Leaf):</strong> Hub-and-spoke topology with controlled communication</li>
        </ul>
        
        <h3>Pre-Deployment Planning</h3>
        <p>Successful deployment begins with thorough planning:</p>
        
        <h4>Requirements Analysis:</h4>
        <ul>
            <li>Bandwidth requirements per location</li>
            <li>Application performance needs</li>
            <li>Quality of Service (QoS) requirements</li>
            <li>Security and compliance considerations</li>
            <li>Redundancy and disaster recovery needs</li>
        </ul>
        
        <h4>Network Design Considerations:</h4>
        <ul>
            <li>VLAN design and segmentation strategy</li>
            <li>QoS marking and classification</li>
            <li>Redundancy and protection mechanisms</li>
            <li>Integration with existing network infrastructure</li>
        </ul>
        
        <h3>Implementation Best Practices</h3>
        
        <h4>1. VLAN Management</h4>
        <ul>
            <li>Use consistent VLAN numbering across sites</li>
            <li>Implement proper VLAN tagging strategies</li>
            <li>Document VLAN assignments clearly</li>
            <li>Plan for future VLAN requirements</li>
        </ul>
        
        <h4>2. Quality of Service (QoS)</h4>
        <ul>
            <li>Define traffic classes and priorities</li>
            <li>Implement proper marking at network edge</li>
            <li>Configure bandwidth allocation per service class</li>
            <li>Monitor and adjust QoS policies as needed</li>
        </ul>
        
        <h4>3. Service Level Agreements (SLAs)</h4>
        <ul>
            <li>Define clear performance metrics</li>
            <li>Establish monitoring and reporting procedures</li>
            <li>Implement proactive alerting</li>
            <li>Plan for SLA violation remediation</li>
        </ul>
        
        <h3>Monitoring and Troubleshooting</h3>
        <p>Effective monitoring is crucial for maintaining service quality:</p>
        
        <h4>Key Monitoring Parameters:</h4>
        <ul>
            <li>Bandwidth utilization</li>
            <li>Frame loss and delay</li>
            <li>Jitter and delay variation</li>
            <li>Error rates and performance degradation</li>
        </ul>
        
        <h4>Troubleshooting Tools:</h4>
        <ul>
            <li>Ethernet OAM (Operations, Administration, and Maintenance)</li>
            <li>Connectivity Fault Management (CFM)</li>
            <li>Performance monitoring using Y.1731</li>
            <li>SNMP monitoring and alerting</li>
        </ul>
        
        <h3>Common Pitfalls to Avoid</h3>
        <ul>
            <li>Inadequate bandwidth planning</li>
            <li>Poor QoS implementation</li>
            <li>Insufficient redundancy planning</li>
            <li>Lack of proper documentation</li>
            <li>Inadequate testing before production deployment</li>
        </ul>
        
        <h3>Conclusion</h3>
        <p>Successful Carrier Ethernet deployment requires careful planning, proper implementation, and ongoing monitoring. By following these best practices, organizations can ensure reliable, high-performance connectivity that meets their business requirements.</p>
        ''',
        'date': datetime(2025, 1, 5),
        'author': 'Hilal Saeed',
        'tags': ['Carrier Ethernet', 'L2VPN', 'Service Provider']
    },
    {
        'id': 4,
        'title': 'Python Automation for Network Engineers',
        'excerpt': 'Practical Python scripting techniques for automating network troubleshooting and configuration tasks.',
        'content': '''
        <p>Network automation using Python has revolutionized how network engineers manage and operate networks. This comprehensive guide covers practical automation techniques that every network engineer should know.</p>
        
        <h3>Getting Started with Network Automation</h3>
        <p>Python's simplicity and extensive library ecosystem make it the perfect choice for network automation. Key libraries include:</p>
        
        <h4>Essential Python Libraries:</h4>
        <ul>
            <li><strong>Netmiko:</strong> Multi-vendor SSH connections</li>
            <li><strong>NAPALM:</strong> Network device API abstraction</li>
            <li><strong>Requests:</strong> HTTP API interactions</li>
            <li><strong>Paramiko:</strong> SSH protocol implementation</li>
            <li><strong>PyYAML:</strong> YAML data handling</li>
        </ul>
        
        <h3>Common Automation Use Cases</h3>
        
        <h4>1. Configuration Backup and Restore</h4>
        <p>Automated backup scripts ensure configuration safety:</p>
        <pre><code>import netmiko
from datetime import datetime

def backup_config(device_info):
    connection = netmiko.ConnectHandler(**device_info)
    config = connection.send_command('show running-config')
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"backup_{device_info['host']}_{timestamp}.txt"
    
    with open(filename, 'w') as f:
        f.write(config)
    
    connection.disconnect()
    return filename</code></pre>
        
        <h4>2. Network Device Discovery</h4>
        <p>Automated discovery helps maintain accurate network inventory:</p>
        <pre><code>import subprocess
import ipaddress

def discover_devices(network):
    active_hosts = []
    network_obj = ipaddress.IPv4Network(network)
    
    for host in network_obj.hosts():
        result = subprocess.run(['ping', '-c', '1', str(host)], 
                              stdout=subprocess.DEVNULL)
        if result.returncode == 0:
            active_hosts.append(str(host))
    
    return active_hosts</code></pre>
        
        <h4>3. Configuration Compliance Checking</h4>
        <p>Ensure network devices meet security and operational standards:</p>
        <pre><code>def check_compliance(config, compliance_rules):
    violations = []
    
    for rule in compliance_rules:
        if rule['type'] == 'required':
            if rule['pattern'] not in config:
                violations.append(f"Missing: {rule['description']}")
        elif rule['type'] == 'forbidden':
            if rule['pattern'] in config:
                violations.append(f"Found forbidden: {rule['description']}")
    
    return violations</code></pre>
        
        <h3>Advanced Automation Techniques</h3>
        
        <h4>1. Error Handling and Logging</h4>
        <ul>
            <li>Implement comprehensive exception handling</li>
            <li>Use Python's logging module for audit trails</li>
            <li>Create rollback mechanisms for configuration changes</li>
            <li>Implement retry logic for network operations</li>
        </ul>
        
        <h4>2. Parallel Processing</h4>
        <p>Use threading or multiprocessing for large-scale operations:</p>
        <pre><code>import concurrent.futures

def process_devices_parallel(devices, function):
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        future_to_device = {executor.submit(function, device): device 
                           for device in devices}
        
        results = []
        for future in concurrent.futures.as_completed(future_to_device):
            device = future_to_device[future]
            try:
                result = future.result()
                results.append((device, result))
            except Exception as exc:
                print(f'Device {device} generated an exception: {exc}')
        
        return results</code></pre>
        
        <h3>Integration with Network APIs</h3>
        <p>Modern networks offer REST APIs for automation:</p>
        
        <h4>API Integration Examples:</h4>
        <ul>
            <li>Cisco DNA Center for campus networks</li>
            <li>Cisco SD-WAN vManage APIs</li>
            <li>Juniper Space Network Management Platform</li>
            <li>Arista CloudVision APIs</li>
        </ul>
        
        <h3>Best Practices for Network Automation</h3>
        
        <h4>Development Practices:</h4>
        <ul>
            <li>Use version control (Git) for all scripts</li>
            <li>Implement proper testing in lab environments</li>
            <li>Create modular, reusable functions</li>
            <li>Document code thoroughly</li>
            <li>Follow Python PEP 8 style guidelines</li>
        </ul>
        
        <h4>Operational Practices:</h4>
        <ul>
            <li>Always test in non-production first</li>
            <li>Implement change approval processes</li>
            <li>Create comprehensive logging and monitoring</li>
            <li>Plan for rollback scenarios</li>
            <li>Regular script maintenance and updates</li>
        </ul>
        
        <h3>Conclusion</h3>
        <p>Python automation transforms network operations by reducing manual errors, improving consistency, and enabling rapid response to network issues. Start with simple scripts and gradually build more complex automation workflows as your skills develop.</p>
        ''',
        'date': datetime(2024, 12, 20),
        'author': 'Hilal Saeed',
        'tags': ['Python', 'Automation', 'Network Engineering']
    },
    {
        'id': 5,
        'title': 'Azure ExpressRoute Implementation Guide',
        'excerpt': 'Step-by-step guide to implementing and managing Azure ExpressRoute connections for hybrid cloud environments.',
        'content': '''
        <p>Azure ExpressRoute provides private connectivity between on-premises infrastructure and Microsoft Azure, bypassing the public internet for improved security, reliability, and performance. This guide covers the complete implementation process.</p>
        
        <h3>Understanding Azure ExpressRoute</h3>
        <p>ExpressRoute creates dedicated connections between your network and Azure through connectivity providers, offering predictable performance and enhanced security for hybrid cloud deployments.</p>
        
        <h4>ExpressRoute Benefits:</h4>
        <ul>
            <li>Private connectivity with no internet exposure</li>
            <li>Predictable bandwidth and latency</li>
            <li>Built-in redundancy and high availability</li>
            <li>Support for multiple Azure regions</li>
            <li>Integration with on-premises routing</li>
        </ul>
        
        <h3>Planning Your ExpressRoute Implementation</h3>
        
        <h4>1. Connectivity Model Selection</h4>
        <p>Choose the appropriate connectivity model:</p>
        <ul>
            <li><strong>Provider-based:</strong> Through network service providers</li>
            <li><strong>Direct:</strong> Direct connection to Microsoft edge</li>
            <li><strong>Cloud Exchange:</strong> Through cloud exchange providers</li>
        </ul>
        
        <h4>2. Bandwidth Requirements</h4>
        <ul>
            <li>Assess current and future bandwidth needs</li>
            <li>Consider peak usage patterns</li>
            <li>Plan for disaster recovery scenarios</li>
            <li>Account for backup and replication traffic</li>
        </ul>
        
        <h4>3. Routing Design</h4>
        <ul>
            <li>BGP AS number assignment</li>
            <li>IP address space planning</li>
            <li>Route filtering requirements</li>
            <li>Redundancy and failover design</li>
        </ul>
        
        <h3>Implementation Steps</h3>
        
        <h4>Step 1: Create ExpressRoute Circuit</h4>
        <pre><code># Azure CLI command to create ExpressRoute circuit
az network express-route create \\
  --resource-group MyResourceGroup \\
  --name MyExpressRouteCircuit \\
  --peering-location "Silicon Valley" \\
  --bandwidth 1000 \\
  --provider "Equinix" \\
  --sku-family MeteredData \\
  --sku-tier Standard</code></pre>
        
        <h4>Step 2: Configure BGP Peering</h4>
        <p>Set up BGP peering for different routing domains:</p>
        <ul>
            <li><strong>Azure Private Peering:</strong> For Azure VNet connectivity</li>
            <li><strong>Microsoft Peering:</strong> For Office 365 and Azure PaaS services</li>
            <li><strong>Azure Public Peering:</strong> (Deprecated - use Microsoft Peering)</li>
        </ul>
        
        <h4>Step 3: Configure Virtual Network Gateway</h4>
        <pre><code># Create VNet Gateway for ExpressRoute
az network vnet-gateway create \\
  --resource-group MyResourceGroup \\
  --name MyVNetGateway \\
  --vnet MyVNet \\
  --gateway-type ExpressRoute \\
  --sku Standard</code></pre>
        
        <h4>Step 4: Connect Circuit to VNet</h4>
        <pre><code># Link ExpressRoute circuit to VNet
az network vpn-connection create \\
  --resource-group MyResourceGroup \\
  --name MyConnection \\
  --vnet-gateway1 MyVNetGateway \\
  --express-route-circuit2 MyExpressRouteCircuit</code></pre>
        
        <h3>Routing Configuration</h3>
        
        <h4>On-Premises Router Configuration Example:</h4>
        <pre><code>router bgp 65001
 bgp router-id 192.168.1.1
 neighbor 192.168.100.1 remote-as 12076
 neighbor 192.168.100.1 soft-reconfiguration inbound
 neighbor 192.168.100.1 route-map AZURE-IN in
 neighbor 192.168.100.1 route-map AZURE-OUT out
 
 address-family ipv4
  network 10.0.0.0 mask 255.255.0.0
  neighbor 192.168.100.1 activate</code></pre>
        
        <h3>Security Considerations</h3>
        
        <h4>Network Security:</h4>
        <ul>
            <li>Implement Network Security Groups (NSGs)</li>
            <li>Use Azure Firewall for traffic inspection</li>
            <li>Configure route filtering for Microsoft peering</li>
            <li>Implement monitoring and logging</li>
        </ul>
        
        <h4>Access Control:</h4>
        <ul>
            <li>Role-based access control (RBAC)</li>
            <li>Multi-factor authentication</li>
            <li>Conditional access policies</li>
            <li>Regular access reviews</li>
        </ul>
        
        <h3>Monitoring and Troubleshooting</h3>
        
        <h4>Key Metrics to Monitor:</h4>
        <ul>
            <li>Circuit bandwidth utilization</li>
            <li>BGP session status</li>
            <li>Packet loss and latency</li>
            <li>Route advertisement status</li>
        </ul>
        
        <h4>Common Issues and Solutions:</h4>
        <ul>
            <li><strong>BGP session down:</strong> Check physical connectivity and BGP configuration</li>
            <li><strong>Route propagation issues:</strong> Verify route maps and filtering</li>
            <li><strong>Performance problems:</strong> Monitor bandwidth utilization and QoS settings</li>
            <li><strong>Connectivity intermittent:</strong> Check for link flapping and redundancy configuration</li>
        </ul>
        
        <h3>Best Practices</h3>
        
        <h4>Design Best Practices:</h4>
        <ul>
            <li>Always implement redundant circuits</li>
            <li>Use different peering locations for redundancy</li>
            <li>Implement proper route filtering</li>
            <li>Plan IP addressing carefully</li>
            <li>Document all configurations thoroughly</li>
        </ul>
        
        <h4>Operational Best Practices:</h4>
        <ul>
            <li>Regular monitoring and maintenance</li>
            <li>Automated alerting for circuit issues</li>
            <li>Regular testing of failover scenarios</li>
            <li>Keep firmware and software updated</li>
            <li>Maintain emergency contact information</li>
        </ul>
        
        <h3>Conclusion</h3>
        <p>Azure ExpressRoute provides reliable, high-performance connectivity for hybrid cloud environments. Proper planning, implementation, and ongoing management ensure optimal performance and security for your Azure connectivity needs.</p>
        ''',
        'date': datetime(2024, 12, 15),
        'author': 'Hilal Saeed',
        'tags': ['Azure', 'ExpressRoute', 'Cloud Networking']
    }
]

@app.route('/blog')
def blog():
    """Blog page"""
    return render_template('blog.html', posts=blog_posts)

@app.route('/blog/<int:post_id>')
def blog_post(post_id):
    """Individual blog post page"""
    post = next((post for post in blog_posts if post['id'] == post_id), None)
    if post is None:
        return render_template('404.html'), 404
    return render_template('blog_post.html', post=post)

@app.route('/toggle-theme')
def toggle_theme():
    current_theme = session.get('theme', 'light')
    if current_theme == 'dark':
        session['theme'] = 'light'
    else:
        session['theme'] = 'dark'
    
    # Safely redirect back to the previous page
    current_page = request.args.get('current_page', '/')
    # Only allow relative paths to prevent open redirect vulnerability
    if current_page.startswith('/'):
        return redirect(current_page)
    else:
        return redirect('/')

@app.route('/blog/search')
def blog_search():
    query = request.args.get('q', '').lower()
    
    if not query:
        return jsonify([])
    
    # Search through blog posts
    matching_posts = []
    for post in blog_posts:
        # Search in title, excerpt, and content
        if (query in post['title'].lower() or 
            query in post['excerpt'].lower() or 
            query in post.get('content', '').lower()):
            matching_posts.append({
                'id': post['id'],
                'title': post['title'],
                'excerpt': post['excerpt'][:150] + '...' if len(post['excerpt']) > 150 else post['excerpt'],
                'url': f"/blog/post/{post['id']}"
            })
    
    return jsonify(matching_posts[:5])  # Return max 5 results

@app.route('/api/contact', methods=['POST'])
def contact():
    app.logger.info("✅ Contact route was triggered")
    try:
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        app.logger.info(f"Form data received - Name: {name}, Email: {email}, Message: {message}")
        app.logger.info(f"Using Gmail username: {app.config.get('MAIL_USERNAME')}")

        # Build email
        msg = Message(
            subject=f"New Contact Form Submission from {name}",
            recipients=["hilalsaeed01@gmail.com"],  # your inbox
            body=f"""
You got a new message from your portfolio site:

Name: {name}
Email: {email}
Message:
{message}
"""
        )

        mail.send(msg)
        app.logger.info(f"Email sent successfully from {name} ({email})")

        return jsonify({
            'status': 'success',
            'message': '✅ Your message has been sent successfully!'
        })
    except Exception as e:
        app.logger.error(f"Error sending contact form email: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': '❌ Sorry, there was an error sending your message. Please try again.'
        }), 500