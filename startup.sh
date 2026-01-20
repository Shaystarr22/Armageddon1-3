#!/bin/bash
yum update -y
yum install -y httpd
systemctl enable httpd
systemctl start httpd

cat > /var/www/html/index.html << 'EOF'
<!DOCTYPE html>
<html>
<body style="background:#111827;color:white;text-align:center;">
<h1>Christopher Alexander</h1>

<section>
<h2>About Me</h2>
<p>Launched automatically by EC2 User Data.</p>
</section>

<section>
<h2>Project Description</h2>
<p>Apache installed at boot and serves this page over HTTP.</p>
<img src="https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=800">
</section>

<section>
<h2>Contact</h2>
<p>christopheralexander19799@gmail.com</p>
</section>
</body>
</html>
EOF

