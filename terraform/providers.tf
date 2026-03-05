# =============================================================================
# Van Escolar - Terraform Configuration
# =============================================================================
# Deploy de API Python/FastAPI na OCI Free Tier
# =============================================================================

terraform {
  required_version = ">= 1.0.0"

  required_providers {
    oci = {
      source  = "oracle/oci"
      version = "~> 5.0"
    }
    
    null = {
      source  = "hashicorp/null"
      version = "~> 3.0"
    }
    
    local = {
      source  = "hashicorp/local"
      version = "~> 2.0"
    }
  }
  
  backend "local" {
    # Em produção, usar backend remoto (OCI Object Storage, S3, etc.)
    path = "terraform.tfstate"
  }
}

# =============================================================================
# Provider Configuration
# =============================================================================

provider "oci" {
  tenancy_ocid     = var.tenancy_ocid
  user_ocid        = var.user_ocid
  fingerprint      = var.fingerprint
  private_key_path = var.private_key_path
  region           = var.region
}

# =============================================================================
# Variables
# =============================================================================

variable "tenancy_ocid" {
  description = "OCID of your tenancy"
  type        = string
}

variable "user_ocid" {
  description = "OCID of the user"
  type        = string
}

variable "fingerprint" {
  description = "Fingerprint of the API key"
  type        = string
}

variable "private_key_path" {
  description = "Path to the private key"
  type        = string
  default     = "~/.oci/oci_api_key.pem"
}

variable "region" {
  description = "OCI region"
  type        = string
  default     = "sa-saopaulo-1"
}

variable "compartment_ocid" {
  description = "OCID of the compartment"
  type        = string
}

variable "ssh_public_key" {
  description = "SSH public key for instance access"
  type        = string
}

variable "ssh_private_key_path" {
  description = "Path to SSH private key for provisioners"
  type        = string
  default     = "~/.ssh/id_ed25519"
}

# =============================================================================
# Free Tier Shape Configuration
# =============================================================================

variable "instance_shape" {
  description = "Instance shape (VM.Standard.A1.Flex for Free Tier)"
  type        = string
  default     = "VM.Standard.A1.Flex"
}

variable "ocpus" {
  description = "Number of OCPUs (1-4 for Free Tier)"
  type        = number
  default     = 2
}

variable "memory_in_gbs" {
  description = "Memory in GB (1-24 for Free Tier, max 6GB per OCPU)"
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

# =============================================================================
# Application Configuration
# =============================================================================

variable "app_name" {
  description = "Application name"
  type        = string
  default     = "van-escolar"
}

variable "app_environment" {
  description = "Environment (dev, staging, prod)"
  type        = string
  default     = "prod"
}

variable "app_port" {
  description = "Application port"
  type        = number
  default     = 8080
}

variable "jwt_secret" {
  description = "JWT secret key"
  type        = string
  sensitive   = true
}

variable "db_driver" {
  description = "Database driver (sqlite or postgres)"
  type        = string
  default     = "sqlite"
}

variable "enable_https" {
  description = "Enable HTTPS with Let's Encrypt"
  type        = bool
  default     = false
}

variable "domain_name" {
  description = "Custom domain name (optional)"
  type        = string
  default     = ""
}

# =============================================================================
# Tags
# =============================================================================

variable "default_tags" {
  description = "Default tags for all resources"
  type        = map(string)
  default = {
    Application = "van-escolar"
    ManagedBy   = "terraform"
    Environment = "prod"
  }
}
