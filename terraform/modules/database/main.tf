# =============================================================================
# Database Module - Optional PostgreSQL (or use SQLite)
# =============================================================================
# Para Free Tier, pode usar SQLite (padrão) ou PostgreSQL em container
# =============================================================================

variable "compartment_ocid" {
  description = "Compartment OCID"
  type        = string
}

variable "subnet_id" {
  description = "Subnet ID"
  type        = string
}

variable "security_list_id" {
  description = "Security List ID"
  type        = string
}

variable "db_name" {
  description = "Database name"
  type        = string
  default     = "vanescolar"
}

variable "db_password" {
  description = "Database password"
  type        = string
  sensitive   = true
}

variable "use_managed_database" {
  description = "Use OCI Managed Database (not available in all free tier regions)"
  type        = bool
  default     = false
}

variable "default_tags" {
  description = "Default tags"
  type        = map(string)
  default     = {}
}

# =============================================================================
# Para SQLite, não precisamos de recursos adicionais
# O banco de dados é um arquivo no sistema de arquivos
# =============================================================================

# Se quiser usar PostgreSQL em container, adicionar no docker-compose
# Este módulo é placeholder para expansão futura

output "db_host" {
  value       = "localhost"
  description = "Database host (localhost for SQLite)"
}

output "db_port" {
  value       = "5432"
  description = "Database port"
}

output "db_name" {
  value       = var.db_name
  description = "Database name"
}

output "connection_string" {
  value       = "sqlite:///van_escolar.db"
  description = "Database connection string"
}
