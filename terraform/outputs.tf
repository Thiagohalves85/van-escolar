# =============================================================================
# Van Escolar - Terraform Outputs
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

output "instance_name" {
  description = "Display name of the compute instance"
  value       = module.compute.instance_name
}

output "vcn_id" {
  description = "OCID of the VCN"
  value       = module.vcn.vcn_id
}

output "vcn_cidr" {
  description = "CIDR block of the VCN"
  value       = module.vcn.vcn_cidr
}

output "public_subnet_id" {
  description = "OCID of the public subnet"
  value       = module.vcn.public_subnet_id
}

output "public_subnet_cidr" {
  description = "CIDR block of the public subnet"
  value       = module.vcn.public_subnet_cidr
}

output "private_subnet_id" {
  description = "OCID of the private subnet"
  value       = module.vcn.private_subnet_id
}

output "private_subnet_cidr" {
  description = "CIDR block of the private subnet"
  value       = module.vcn.private_subnet_cidr
}

output "internet_gateway_id" {
  description = "OCID of the Internet Gateway"
  value       = module.vcn.internet_gateway_id
}

output "nat_gateway_id" {
  description = "OCID of the NAT Gateway"
  value       = module.vcn.nat_gateway_id
}

output "api_url" {
  description = "Base URL of the deployed API"
  value       = "http://${module.compute.instance_public_ip}"
}

output "api_health_url" {
  description = "Health check URL of the API"
  value       = "http://${module.compute.instance_public_ip}/health"
}

output "swagger_url" {
  description = "Swagger UI URL"
  value       = "http://${module.compute.instance_public_ip}/docs"
}

output "redoc_url" {
  description = "ReDoc UI URL"
  value       = "http://${module.compute.instance_public_ip}/redoc"
}

output "ssh_command" {
  description = "SSH command to connect to the instance"
  value       = "ssh -i ~/.ssh/id_ed25519 opc@${module.compute.instance_public_ip}"
}

output "deploy_summary" {
  description = "Summary of the deployment"
  value       = <<-EOT
    =================================================================
    Van Escolar - Deployment Summary
    =================================================================
    
    Instance: ${module.compute.instance_name}
    Public IP: ${module.compute.instance_public_ip}
    Private IP: ${module.compute.instance_private_ip}
    
    API URLs:
    - Base: http://${module.compute.instance_public_ip}
    - Health: http://${module.compute.instance_public_ip}/health
    - Swagger: http://${module.compute.instance_public_ip}/docs
    - ReDoc: http://${module.compute.instance_public_ip}/redoc
    
    SSH Command:
    ssh -i ~/.ssh/id_ed25519 opc@${module.compute.instance_public_ip}
    
    Network:
    - VCN: ${module.vcn.vcn_id}
    - VCN CIDR: ${module.vcn.vcn_cidr}
    - Public Subnet: ${module.vcn.public_subnet_cidr}
    - Private Subnet: ${module.vcn.private_subnet_cidr}
    
    =================================================================
    EOT
}
