terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

module "cloudops_app" {
  source = "./modules/docker-container"

  container_name  = var.container_name
  container_image = var.container_image
  external_port   = var.external_port
}
