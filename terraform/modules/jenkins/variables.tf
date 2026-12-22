variable "project_name" {
  description = "Project name"
  type        = string
}

variable "vpc_id" {
  description = "Existing VPC ID"
  type        = string
}

variable "public_subnet_id" {
  description = "Public subnet for Jenkins EC2"
  type        = string
}

variable "allowed_ip_cidr" {
  description = "Public IP allowed to access Jenkins"
  type        = string
}

variable "cluster_name" {
  description = "Existing EKS cluster name"
  type        = string
}

variable "ecr_repository_arn" {
  description = "Existing ECR repository ARN"
  type        = string
}
