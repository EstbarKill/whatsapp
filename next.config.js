/** @type {import('next').NextConfig} */
const nextConfig = {
  // Para mejor rendimiento
  experimental: {
    optimizeCss: true,
  },
  // Para imágenes optimizadas
  images: {
    domains: ["tu-dominio.com"],
    unoptimized: true,
  },
  eslint: {
    ignoreDuringBuilds: true,
  },
  typescript: {
    ignoreBuildErrors: true,
  },
}

module.exports = nextConfig
