# =============================================================================
# Van Escolar - Main Terraform Configuration
# =============================================================================
# Deploy completo da API Python/FastAPI na OCI Free Tier
# =============================================================================

# =============================================================================
# Data Sources
# =============================================================================

data "oci_identity_availability_domains" "ads" {
  compartment_id = var.compartment_ocid
}

# =============================================================================
# VCN Module
# =============================================================================

module "vcn" {
  source = "./modules/vcn"
  
  compartment_ocid     = var.compartment_ocid
  vcn_name             = "${var.app_name}-vcn"
  dns_label            = "vanescolar"
  public_subnet_cidr   = "10.0.1.0/24"
  private_subnet_cidr  = "10.0.2.0/24"
  default_tags         = var.default_tags
}

# =============================================================================
# Compute Module
# =============================================================================

module "compute" {
  source = "./modules/compute"
  
  compartment_ocid    = var.compartment_ocid
  availability_domain = data.oci_identity_availability_domains.ads.availability_domains[0].name
  instance_shape      = var.instance_shape
  ocpus               = var.ocpus
  memory_in_gbs       = var.memory_in_gbs
  instance_os         = var.instance_os
  os_version          = var.os_version
  subnet_id           = module.vcn.public_subnet_id
  ssh_public_key      = var.ssh_public_key
  app_name            = var.app_name
  app_port            = var.app_port
  jwt_secret          = var.jwt_secret
  db_driver           = var.db_driver
  enable_https        = var.enable_https
  domain_name         = var.domain_name
  default_tags        = var.default_tags
  
  depends_on = [module.vcn]
}

# =============================================================================
# Database Module (Optional - SQLite by default)
# =============================================================================

module "database" {
  source = "./modules/database"
  
  compartment_ocid   = var.compartment_ocid
  subnet_id          = module.vcn.private_subnet_id
  security_list_id   = module.vcn.security_list_private_id
  db_password        = random_password.db_password.result
  
  depends_on = [module.vcn]
}

# =============================================================================
# Random Password Generator
# =============================================================================

resource "random_password" "db_password" {
  length           = 32
  special          = true
  override_special = "!#$%&*()-_=+[]{}<>:?"
}

resource "random_password" "jwt_secret" {
  count = var.jwt_secret == "" ? 1 : 0
  length           = 64
  special          = true
  override_special = "!#$%&*()-_=+[]{}<>:?"
}

# =============================================================================
# Local File - Deployment Instructions
# =============================================================================

locals {
  deploy_instructions = <<-EOT
=================================================================
Van Escolar - Deployment Instructions
=================================================================

1. Apply Terraform:
   terraform init
   terraform plan -out=tfplan
   terraform apply tfplan

2. Wait for instance to be ready (3-5 minutes)

3. Test API:
   curl http://${module.compute.instance_public_ip}/health
   curl http://${module.compute.instance_public_ip}/api/auth/register \\
     -H "Content-Type: application/json" \\
     -d '{"email":"test@email.com","senha":"test123","tipo_usuario":"RESPONSAVEL"}'

4. Access Swagger UI:
   http://${module.compute.instance_public_ip}/docs

=================================================================
Instance Details:
=================================================================
Public IP: ${module.compute.instance_public_ip}
Private IP: ${module.compute.instance_private_ip}
Instance ID: ${module.compute.instance_id}
=================================================================
EOT
}

resource "local_file" "deploy_instructions" {
  content  = local.deploy_instructions
  filename = "${path.module}/deploy_instructions.txt"
}

# =============================================================================
# Outputs
# =============================================================================

output "instance_public_ip" {
  description = "Public IP address of the compute instance"
  value       = module.compute.instance_public_ip
}

output "instance_private_ip" {
  description = "Private IP address of the compute instance"
  value       = module.compute.instance_private_ip
}

output "instance_id" {
  description = "OCID of the compute instance"
  value       = module.compute.instance_id
}

output "vcn_id" {
  description = "OCID of the VCN"
  value       = module.vcn.vcn_id
}

output "public_subnet_id" {
  description = "OCID of the public subnet"
  value       = module.vcn.public_subnet_id
}

output "api_url" {
  description = "API base URL"
  value       = "http://${module.compute.instance_public_ip}"
}

output "swagger_url" {
  description = "Swagger UI URL"
  value       = "http://${module.compute.instance_public_ip}/docs"
}

output "health_check_url" {
  description = "Health check URL"
  value       = "http://${module.compute.instance_public_ip}/health"
}
