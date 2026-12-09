output "container_name" {
  value = docker_container.web.name
}

output "access_url" {
  value = "http://localhost:${var.external_port}"
}

output "image_id" {
  value = docker_image.nginx.image_id
}