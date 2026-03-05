# =============================================================================
# VCN Module - Virtual Cloud Network
# =============================================================================
# Cria VCN, subnets, internet gateway, route tables e security lists
# =============================================================================

variable "compartment_ocid" {
  description = "Compartment OCID"
  type        = string
}

variable "vcn_cidr" {
  description = "CIDR block for VCN"
  type        = string
  default     = "10.0.0.0/16"
}

variable "vcn_name" {
  description = "VCN display name"
  type        = string
  default     = "van-escolar-vcn"
}

variable "dns_label" {
  description = "DNS label for VCN"
  type        = string
  default     = "vanescolar"
}

variable "public_subnet_cidr" {
  description = "CIDR for public subnet"
  type        = string
  default     = "10.0.1.0/24"
}

variable "private_subnet_cidr" {
  description = "CIDR for private subnet (database)"
  type        = string
  default     = "10.0.2.0/24"
}

variable "default_tags" {
  description = "Default tags"
  type        = map(string)
  default     = {}
}

# =============================================================================
# VCN
# =============================================================================

resource "oci_core_vcn" "main" {
  compartment_id = var.compartment_ocid
  cidr_blocks    = [var.vcn_cidr]
  display_name   = var.vcn_name
  dns_label      = var.dns_label
  
  freeform_tags = var.default_tags
}

# =============================================================================
# Internet Gateway
# =============================================================================

resource "oci_core_internet_gateway" "main" {
  compartment_id = var.compartment_ocid
  display_name   = "${var.vcn_name}-igw"
  vcn_id         = oci_core_vcn.main.id
  
  freeform_tags = var.default_tags
}

# =============================================================================
# NAT Gateway (para instâncias privadas)
# =============================================================================

resource "oci_core_nat_gateway" "main" {
  compartment_id = var.compartment_ocid
  display_name   = "${var.vcn_name}-nat-gw"
  vcn_id         = oci_core_vcn.main.id
  block_traffic  = false
  
  freeform_tags = var.default_tags
}

# =============================================================================
# Service Gateway (para OCI services)
# =============================================================================

data "oci_core_services" "services" {
  filter {
    name   = "name"
    values = ["All .* Services In Oracle Services Network"]
    regex  = true
  }
}

resource "oci_core_service_gateway" "main" {
  compartment_id = var.compartment_ocid
  display_name   = "${var.vcn_name}-service-gw"
  vcn_id         = oci_core_vcn.main.id
  
  services {
    service_id = data.oci_core_services.services.services[0].id
  }
  
  freeform_tags = var.default_tags
}

# =============================================================================
# Route Table - Public
# =============================================================================

resource "oci_core_route_table" "public" {
  compartment_id = var.compartment_ocid
  vcn_id         = oci_core_vcn.main.id
  display_name   = "${var.vcn_name}-public-rt"
  
  route_rules {
    destination       = "0.0.0.0/0"
    destination_type  = "CIDR_BLOCK"
    network_entity_id = oci_core_internet_gateway.main.id
  }
  
  freeform_tags = var.default_tags
}

# =============================================================================
# Route Table - Private
# =============================================================================

resource "oci_core_route_table" "private" {
  compartment_id = var.compartment_ocid
  vcn_id         = oci_core_vcn.main.id
  display_name   = "${var.vcn_name}-private-rt"
  
  route_rules {
    destination       = "0.0.0.0/0"
    destination_type  = "CIDR_BLOCK"
    network_entity_id = oci_core_nat_gateway.main.id
  }
  
  route_rules {
    destination       = data.oci_core_services.services.services[0].cidr_block
    destination_type  = "SERVICE_CIDR_BLOCK"
    network_entity_id = oci_core_service_gateway.main.id
  }
  
  freeform_tags = var.default_tags
}

# =============================================================================
# Security List - Public
# =============================================================================

resource "oci_core_security_list" "public" {
  compartment_id = var.compartment_ocid
  vcn_id         = oci_core_vcn.main.id
  display_name   = "${var.vcn_name}-public-sl"
  
  # SSH (22) - Apenas para IPs conhecidos em produção
  ingress_security_rules {
    protocol    = "6"
    source      = "0.0.0.0/0"
    source_type = "CIDR_BLOCK"
    
    tcp_options {
      min = 22
      max = 22
    }
  }
  
  # HTTP (80)
  ingress_security_rules {
    protocol    = "6"
    source      = "0.0.0.0/0"
    source_type = "CIDR_BLOCK"
    
    tcp_options {
      min = 80
      max = 80
    }
  }
  
  # HTTPS (443)
  ingress_security_rules {
    protocol    = "6"
    source      = "0.0.0.0/0"
    source_type = "CIDR_BLOCK"
    
    tcp_options {
      min = 443
      max = 443
    }
  }
  
  # API Port (8080)
  ingress_security_rules {
    protocol    = "6"
    source      = "0.0.0.0/0"
    source_type = "CIDR_BLOCK"
    
    tcp_options {
      min = 8080
      max = 8080
    }
  }
  
  # Egress - Allow all
  egress_security_rules {
    protocol      = "all"
    destination   = "0.0.0.0/0"
    destination_type = "CIDR_BLOCK"
  }
  
  freeform_tags = var.default_tags
}

# =============================================================================
# Security List - Private (Database)
# =============================================================================

resource "oci_core_security_list" "private" {
  compartment_id = var.compartment_ocid
  vcn_id         = oci_core_vcn.main.id
  display_name   = "${var.vcn_name}-private-sl"
  
  # Allow PostgreSQL from public subnet
  ingress_security_rules {
    protocol    = "6"
    source      = var.public_subnet_cidr
    source_type = "CIDR_BLOCK"
    
    tcp_options {
      min = 5432
      max = 5432
    }
  }
  
  # Allow SSH from public subnet
  ingress_security_rules {
    protocol    = "6"
    source      = var.public_subnet_cidr
    source_type = "CIDR_BLOCK"
    
    tcp_options {
      min = 22
      max = 22
    }
  }
  
  # Egress - Allow all
  egress_security_rules {
    protocol      = "all"
    destination   = "0.0.0.0/0"
    destination_type = "CIDR_BLOCK"
  }
  
  freeform_tags = var.default_tags
}

# =============================================================================
# Public Subnet
# =============================================================================

resource "oci_core_subnet" "public" {
  compartment_id      = var.compartment_ocid
  vcn_id              = oci_core_vcn.main.id
  cidr_block          = var.public_subnet_cidr
  display_name        = "${var.vcn_name}-public-subnet"
  dns_label           = "public"
  security_list_ids   = [oci_core_security_list.public.id]
  route_table_id      = oci_core_route_table.public.id
  subnet_access       = "PUBLIC"
  prohibit_public_ip_on_vnic = false
  
  freeform_tags = var.default_tags
}

# =============================================================================
# Private Subnet
# =============================================================================

resource "oci_core_subnet" "private" {
  compartment_id      = var.compartment_ocid
  vcn_id              = oci_core_vcn.main.id
  cidr_block          = var.private_subnet_cidr
  display_name        = "${var.vcn_name}-private-subnet"
  dns_label           = "private"
  security_list_ids   = [oci_core_security_list.private.id]
  route_table_id      = oci_core_route_table.private.id
  subnet_access       = "PRIVATE"
  prohibit_public_ip_on_vnic = true
  
  freeform_tags = var.default_tags
}

# =============================================================================
# Outputs
# =============================================================================

output "vcn_id" {
  value = oci_core_vcn.main.id
}

output "vcn_cidr" {
  value = oci_core_vcn.main.cidr_blocks[0]
}

output "public_subnet_id" {
  value = oci_core_subnet.public.id
}

output "public_subnet_cidr" {
  value = oci_core_subnet.public.cidr_block
}

output "private_subnet_id" {
  value = oci_core_subnet.private.id
}

output "private_subnet_cidr" {
  value = oci_core_subnet.private.cidr_block
}

output "internet_gateway_id" {
  value = oci_core_internet_gateway.main.id
}

output "nat_gateway_id" {
  value = oci_core_nat_gateway.main.id
}

output "security_list_public_id" {
  value = oci_core_security_list.public.id
}

output "security_list_private_id" {
  value = oci_core_security_list.private.id
}

output "internet_gateway_id" {
  value = oci_core_internet_gateway.main.id
}

output "nat_gateway_id" {
  value = oci_core_nat_gateway.main.id
}
