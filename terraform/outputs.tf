
output "vpc_id" {
  value = module.vpc.vpc_id
}

output "public_subnet_ids" {
  value = module.vpc.public_subnet_ids
}

output "private_subnet_ids" {
  value = module.vpc.private_subnet_ids
}


output "eks_cluster_name" {
  value = module.eks.cluster_name
}

output "eks_cluster_endpoint" {
  value = module.eks.cluster_endpoint
}


output "ecr_repository_url" {
  value = aws_ecr_repository.app.repository_url
}

output "jenkins_instance_id" {
  description = "Jenkins EC2 instance ID"
  value       = module.jenkins.jenkins_instance_id
}

output "jenkins_public_ip" {
  description = "Jenkins EC2 public IP"
  value       = module.jenkins.jenkins_public_ip
}

output "jenkins_public_dns" {
  description = "Jenkins EC2 public DNS"
  value       = module.jenkins.jenkins_public_dns
}

output "jenkins_security_group_id" {
  description = "Jenkins security group ID"
  value       = module.jenkins.jenkins_security_group_id
}

output "jenkins_iam_role_arn" {
  description = "Jenkins IAM role ARN"
  value       = module.jenkins.jenkins_iam_role_arn
}
