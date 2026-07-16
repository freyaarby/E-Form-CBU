<template>
  <div class="card shadow-sm border-0 rounded-3 mb-4 bg-white">
    <div class="card-body d-flex align-items-center p-3">
      <!-- Icon Kotak Biru -->
      <div 
        class="bg-primary text-white d-flex align-items-center justify-content-center rounded-3 me-3" 
        style="width: 45px; height: 45px;"
      >
        <i class="bi bi-file-earmark-text-fill fs-4"></i>
      </div>
      <!-- Judul Banner -->
      <h5 class="card-title mb-0 fw-bold text-dark">Sistem Form Digital CBU</h5>
    </div>
  </div>
</template>

<script>
export default {
  name: 'HeaderForm'
}
</script>

<style scoped>
.card {
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05) !important;
}
</style>