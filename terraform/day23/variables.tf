variable "container_name" {
  type        = string
  description = "CloudOps application container name"
}

variable "container_image" {
  type        = string
  description = "Docker image for the application"
}

variable "external_port" {
  type        = number
  description = "Host port exposed by the application"
}
