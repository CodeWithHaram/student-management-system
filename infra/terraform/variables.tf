variable "image_name" {
  description = "Docker image to run"
  type        = string
  default     = "nginx:alpine"
}

variable "container_name" {
  description = "Name of the container"
  type        = string
  default     = "tf-nginx-server"
}

variable "external_port" {
  description = "Host port (use 8081 to avoid clashing with the app on 5000)"
  type        = number
  default     = 8081
}