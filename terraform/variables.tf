variable "aws_region" {
  description = "AWS region for deployment."
  type        = string
  default     = "ap-southeast-1"
}

variable "aws_profile" {
  description = "Local AWS CLI profile name."
  type        = string
  default     = "default"
}

variable "project_name" {
  description = "Project name used in resource naming."
  type        = string
  default     = "myanmar-cloud-data-platform"
}

variable "environment" {
  description = "Environment name such as dev."
  type        = string
  default     = "dev"
}

variable "bucket_name" {
  description = "Globally unique S3 bucket name for the data lake."
  type        = string
}

variable "enable_redshift_serverless" {
  description = "Whether to create Redshift Serverless resources."
  type        = bool
  default     = false
}

variable "redshift_admin_username" {
  description = "Admin username for Redshift Serverless."
  type        = string
  default     = "awsuser"
}

variable "redshift_admin_password" {
  description = "Admin password for Redshift Serverless."
  type        = string
  sensitive   = true
  default     = null
}

variable "glue_database_name" {
  description = "Glue Data Catalog database name."
  type        = string
  default     = "myanmar_retail_catalog"
}
