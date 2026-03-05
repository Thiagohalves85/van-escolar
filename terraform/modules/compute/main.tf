# =============================================================================
# Compute Module - OCI Instance para API Python
# =============================================================================
# Cria compute instance com setup automático da aplicação
# =============================================================================

variable "compartment_ocid" {
  description = "Compartment OCID"
  type        = string
}

variable "availability_domain" {
  description = "Availability Domain"
  type        = string
}

variable "instance_shape" {
  description = "Instance shape"
  type        = string
  default     = "VM.Standard.A1.Flex"
}

variable "ocpus" {
  description = "Number of OCPUs"
  type        = number
  default     = 2
}

variable "memory_in_gbs" {
  description = "Memory in GB"
  type        = number
  default     = 12
}

variable "instance_os" {
  description = "Operating system"
  type        = string
  default     = "Oracle-Linux-9"
}

variable "os_version" {
  description = "OS version"
  type        = string
  default     = "9"
}

variable "subnet_id" {
  description = "Subnet ID for the instance"
  type        = string
}

variable "ssh_public_key" {
  description = "SSH public key"
  type        = string
}

variable "app_name" {
  description = "Application name"
  type        = string
  default     = "van-escolar"
}

variable "app_port" {
  description = "Application port"
  type        = number
  default     = 8080
}

variable "jwt_secret" {
  description = "JWT secret"
  type        = string
  sensitive   = true
}

variable "db_driver" {
  description = "Database driver"
  type        = string
  default     = "sqlite"
}

variable "db_host" {
  description = "Database host"
  type        = string
  default     = ""
}

variable "db_password" {
  description = "Database password"
  type        = string
  sensitive   = true
  default     = ""
}

variable "enable_https" {
  description = "Enable HTTPS"
  type        = bool
  default     = false
}

variable "domain_name" {
  description = "Domain name"
  type        = string
  default     = ""
}

variable "default_tags" {
  description = "Default tags"
  type        = map(string)
  default     = {}
}

# =============================================================================
# Data Source - OS Image
# =============================================================================

data "oci_core_images" "instance_image" {
  compartment_id           = var.compartment_ocid
  operating_system         = var.instance_os
  operating_system_version = var.os_version
  shape                    = var.instance_shape
  sort_by                  = "TIMECREATED"
  sort_order               = "DESC"
  
  filter {
    name   = "lifecycle_state"
    values = ["AVAILABLE"]
  }
}

# =============================================================================
# Cloud Init Script - User Data
# =============================================================================

locals {
  cloud_init_script = <<-EOF
#!/bin/bash
set -e

# Log file
exec > >(tee -a /var/log/van-escolar-setup.log)
exec 2>&1

echo "=== Van Escolar - Setup Script ==="
echo "Started at: $(date)"

# =============================================================================
# 1. System Update
# =============================================================================
echo "Updating system packages..."
dnf update -y
dnf install -y oracle-linux-developer-release-el9

# =============================================================================
# 2. Install Python 3.11
# =============================================================================
echo "Installing Python 3.11..."
dnf install -y python3.11 python3.11-pip python3.11-devel gcc

# Create symlink for python3
alternatives --set python3 /usr/bin/python3.11 || true
ln -sf /usr/bin/python3.11 /usr/bin/python3
ln -sf /usr/bin/pip3.11 /usr/bin/pip3

# =============================================================================
# 3. Install Docker
# =============================================================================
echo "Installing Docker..."
dnf install -y dnf-utils
dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
dnf install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin

systemctl enable docker
systemctl start docker
systemctl status docker

# Add opc user to docker group
usermod -a -G docker opc

# =============================================================================
# 4. Install Nginx (reverse proxy)
# =============================================================================
echo "Installing Nginx..."
dnf install -y nginx

systemctl enable nginx
systemctl start nginx

# =============================================================================
# 5. Create Application Directory
# =============================================================================
echo "Creating application directory..."
mkdir -p /opt/van-escolar
cd /opt/van-escolar

# =============================================================================
# 6. Create Environment File
# =============================================================================
echo "Creating environment file..."
cat > /opt/van-escolar/.env << 'ENVEOF'
APP_PORT=8000
DB_DRIVER=${DB_DRIVER}
DB_DSN=/opt/van-escolar/van_escolar.db
JWT_SECRET=${JWT_SECRET}
ENVEOF

# =============================================================================
# 7. Create Docker Compose File
# =============================================================================
echo "Creating Docker Compose file..."
cat > /opt/van-escolar/docker-compose.yml << 'COMPOSEEOF'
version: '3.8'

services:
  api:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: van-escolar-api
    restart: unless-stopped
    ports:
      - "8000:8000"
    environment:
      - APP_PORT=8000
      - DB_DRIVER=${DB_DRIVER}
      - DB_DSN=/app/data/van_escolar.db
      - JWT_SECRET=${JWT_SECRET}
    volumes:
      - ./data:/app/data
    working_dir: /app
    command: >
      sh -c "python -m uvicorn app.main:app --host 0.0.0.0 --port 8000"
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

  nginx:
    image: nginx:alpine
    container_name: van-escolar-nginx
    restart: unless-stopped
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./nginx/logs:/var/log/nginx
    depends_on:
      - api
    networks:
      - van-escolar-network

networks:
  van-escolar-network:
    driver: bridge
COMPOSEEOF

# =============================================================================
# 8. Create Nginx Configuration
# =============================================================================
echo "Creating Nginx configuration..."
cat > /opt/van-escolar/nginx.conf << 'NGINXEOF'
events {
    worker_connections 1024;
}

http {
    include       /etc/nginx/mime.types;
    default_type  application/octet-stream;

    # Logging
    access_log /var/log/nginx/access.log;
    error_log /var/log/nginx/error.log;

    # Gzip
    gzip on;
    gzip_types text/plain text/css application/json application/javascript text/xml application/xml;

    # Upstream
    upstream van_escolar_api {
        server api:8000;
    }

    # HTTP Server
    server {
        listen 80;
        server_name _;

        # Health check endpoint
        location /health {
            proxy_pass http://van_escolar_api/health;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        # API endpoints
        location /api {
            proxy_pass http://van_escolar_api/api;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            
            # Increase timeout for long operations
            proxy_connect_timeout 60s;
            proxy_send_timeout 60s;
            proxy_read_timeout 60s;
        }

        # Swagger docs
        location /docs {
            proxy_pass http://van_escolar_api/docs;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
        }

        # ReDoc
        location /redoc {
            proxy_pass http://van_escolar_api/redoc;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
        }

        # OpenAPI JSON
        location /openapi.json {
            proxy_pass http://van_escolar_api/openapi.json;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
        }
    }
}
NGINXEOF

# =============================================================================
# 9. Create Dockerfile
# =============================================================================
echo "Creating Dockerfile..."
cat > /opt/van-escolar/Dockerfile << 'DOCKEREOF'
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    python3-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app/ ./app/

# Create data directory
RUN mkdir -p /app/data

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
DOCKEREOF

# =============================================================================
# 10. Create requirements.txt
# =============================================================================
echo "Creating requirements.txt..."
cat > /opt/van-escolar/requirements.txt << 'REQEOF'
fastapi>=0.109.0
uvicorn[standard]>=0.27.0
python-multipart>=0.0.6
sqlalchemy>=2.0.25
psycopg2-binary>=2.9.9
pydantic>=2.5.3
pydantic-settings>=2.1.0
email-validator>=2.1.0
bcrypt>=4.1.2
python-jose[cryptography]>=3.3.0
python-dotenv>=1.0.0
REQEOF

# =============================================================================
# 11. Configure Firewall
# =============================================================================
echo "Configuring firewall..."
firewall-cmd --permanent --add-service=http
firewall-cmd --permanent --add-service=https
firewall-cmd --permanent --add-port=8080/tcp
firewall-cmd --reload

# =============================================================================
# 12. Set Permissions
# =============================================================================
echo "Setting permissions..."
chown -R opc:opc /opt/van-escolar
chmod -R 755 /opt/van-escolar

echo "=== Setup Script Completed ==="
echo "Finished at: $(date)"
EOF
}

  # Script para deploy da aplicação
  deploy_script = <<-EOF
#!/bin/bash
set -e

cd /opt/van-escolar

# Copy application code from /tmp
if [ -d "/tmp/van-escolar-python/app" ]; then
    echo "Deploying new application code..."
    cp -r /tmp/van-escolar-python/app/* /opt/van-escolar/app/
    
    # Restart containers
    docker-compose down
    docker-compose up -d --build
    
    echo "Deploy completed!"
fi
EOF

}

# =============================================================================
# Compute Instance
# =============================================================================

resource "oci_core_instance" "main" {
  availability_domain = var.availability_domain
  compartment_id      = var.compartment_ocid
  display_name        = "${var.app_name}-instance"
  shape               = var.instance_shape
  
  shape_config {
    ocpus         = var.ocpus
    memory_in_gbs = var.memory_in_gbs
  }
  
  source_details {
    source_type = "IMAGE"
    source_id   = data.oci_core_images.instance_image.images[0].id
  }
  
  metadata = {
    ssh_authorized_keys = var.ssh_public_key
    user_data           = base64encode(local.cloud_init_script)
  }
  
  create_vnic_details {
    subnet_id        = var.subnet_id
    display_name     = "${var.app_name}-vnic"
    assign_public_ip = true
  }
  
  freeform_tags = var.default_tags
  
  lifecycle {
    create_before_destroy = true
  }
}

# =============================================================================
# Null Resource - Deploy Application Code
# =============================================================================

resource "null_resource" "deploy_app" {
  depends_on = [oci_core_instance.main]
  
  triggers = {
    instance_id = oci_core_instance.main.id
    # Trigger deploy on code changes (use file hash in real scenario)
    deploy_timestamp = timestamp()
  }
  
  connection {
    type        = "ssh"
    user        = "opc"
    host        = oci_core_instance.main.public_ip
    private_key = file(var.ssh_private_key_path != "" ? var.ssh_private_key_path : "~/.ssh/id_ed25519")
    timeout     = "10m"
  }
  
  # Wait for cloud-init to complete
  provisioner "remote-exec" {
    inline = [
      "cloud-init status --wait || true",
      "sleep 30"
    ]
  }
  
  # Copy application code
  provisioner "file" {
    source      = "${path.module}/../../python"
    destination = "/tmp/van-escolar-python"
  }
  
  # Deploy application
  provisioner "remote-exec" {
    inline = [
      <<-DEPLOY
      #!/bin/bash
      cd /opt/van-escolar
      
      # Copy application code
      if [ -d "/tmp/van-escolar-python/app" ]; then
          cp -r /tmp/van-escolar-python/app/* /opt/van-escolar/app/
      fi
      
      # Build and start containers
      docker-compose down || true
      docker-compose up -d --build
      
      # Wait for service to be healthy
      sleep 30
      
      # Check health
      curl -f http://localhost:8000/health || echo "Health check failed, but continuing..."
      
      # Show status
      docker-compose ps
      DEPLOY
    ]
  }
}

# =============================================================================
# Outputs
# =============================================================================

output "instance_id" {
  value = oci_core_instance.main.id
}

output "instance_public_ip" {
  value = oci_core_instance.main.public_ip
}

output "instance_private_ip" {
  value = oci_core_instance.main.private_ip
}

output "instance_name" {
  value = oci_core_instance.main.display_name
}
