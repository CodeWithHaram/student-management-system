variable "image_name" {
  description = "Docker image to deploy"
  type        = string
  default     = "nginx:alpine"
}

variable "container_name" {
  description = "Name of the container"
  type        = string
  default     = "sms-nginx"
}

variable "network_name" {
  description = "Name of the Docker network"
  type        = string
  default     = "sms-network"
}

variable "external_port" {
  description = "Host port exposed to the browser"
  type        = number
  default     = 8080
}