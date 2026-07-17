<script>
import HeaderForm from "../../../components/HeaderForm.vue";
import api from "../../../api/axios.js";

export default {
  name: 'FormGoodReturn',
  components: {
    HeaderForm
  },
  data() {
    return {
      documentNo: "", 
      form: {
        company: 'Cahaya Boga Utama',
        invoiceNo: '',
        outlet: '',
        reffNo: '',
        date: '',
        stbNo: '',
        cmNo: '',
        generalNote: '',
        items: [
          { name: '', qty: '', uom: '', lot: '', note: '' }
        ]
      }
    }
  },
  mounted() {
    this.loadDocumentNumber();
  },
  methods: {
    addItem() {
      this.form.items.push({ name: '', qty: '', uom: '', lot: '', note: '' })
    },

    removeItem(index) {
      this.form.items.splice(index, 1)
    },

    async handleSubmit() {
      const yakin = confirm("Apakah anda yakin akan membuat form?");
      if (!yakin) return; 

      try {
        const payload = {
          documentNo: this.documentNo,
          ...this.form
        };

        const response = await api.post("/good-return", payload);
        
        alert("Data berhasil disimpan!");
        console.log(response.data);

        this.resetForm();

        await this.loadDocumentNumber();
      } catch (error) {
        console.error(error);
        alert("Gagal menyimpan data!");
      }
    },

    async loadDocumentNumber(){
      try {
        const res = await api.get("/good-return/next-number");
        this.documentNo = res.data.documentNo; 
      } catch (error) {
        console.error("Gagal mengambil nomor urut dokumen:", error);
      }
    },

    resetForm() {
      this.form = {
        company: 'Cahaya Boga Utama',
        invoiceNo: '',
        outlet: '',
        reffNo: '',
        date: '',
        stbNo: '',
        cmNo: '',
        generalNote: '',
        items: [
          { name: '', qty: '', uom: '', lot: '', note: '' }
        ]
      };
    }
  }
}
</script>

<template>
  <div class="container-fluid py-4 bg-light min-vh-100">
    <div class="w-100 min-vh-100 d-flex flex-column">
      
      <!-- Header -->
      <HeaderForm />

      <Transition name="popup" appear>
      <!-- Kontainer Utama Form -->
      <div class="bg-white p-4 p-md-5 rounded-4 shadow-sm border-0 position-relative">
        
        <!-- Judul Form & Badge Dokumen -->
        <div class="d-flex flex-column flex-md-row justify-content-between align-items-start align-items-md-center gap-3 mb-4">
          <h4 class="fw-bold mb-0 text-dark">Form Good Return</h4>
          <span class="document-badge" style="font-size: 0.75rem;">
            {{ documentNo }}
          </span>
        </div>

        <!-- Section: Pilih Perusahaan -->
        <div class="mb-4">
          <div class="d-flex gap-2 mb-2 text-secondary">
            <i class="bi bi-grid-1x2-fill text-primary"></i>
            <span class="fw-semibold small">Pilih Perusahaan</span>
          </div>
          <div class="d-flex gap-2">
            <button 
              type="button" 
              class="btn btn-sm rounded-pill px-3 py-2 fw-medium transition-all"
              :class="form.company === 'Cahaya Boga Utama' ? 'btn-primary' : 'btn-light border text-muted'"
              @click="form.company = 'Cahaya Boga Utama'"
            >
              Cahaya Boga Utama
            </button>
            <button 
              type="button" 
              class="btn btn-sm rounded-pill px-3 py-2 fw-medium transition-all"
              :class="form.company === 'Sunshine Food & Co' ? 'btn-primary' : 'btn-light border text-muted'"
              @click="form.company = 'Sunshine Food & Co'"
            >
              Sunshine Food & Co
            </button>
          </div>
        </div>

        <!-- Section: Input Text Utama -->
        <div class="row g-3 mb-4">
          <div class="col-12">
            <label class="form-label small fw-bold text-dark mb-1">Masukkan Nomor Invoice</label>
            <input 
              type="text" 
              v-model="form.invoiceNo" 
              class="form-control form-control-custom" 
              placeholder="Masukkan Invoice..."
            >
          </div>

          <div class="col-12">
            <label class="form-label small fw-bold text-dark mb-1">Masukkan Outlet</label>
            <input 
              type="text" 
              v-model="form.outlet" 
              class="form-control form-control-custom" 
              placeholder="Masukkan Outlet..."
            >
          </div>

          <!-- Baris Grid untuk Metadata Tambahan -->
          <div class="col-md-6">
            <label class="form-label small fw-bold text-dark mb-1">No. Reff</label>
            <input type="text" v-model="form.reffNo" class="form-control form-control-custom">
          </div>
          <div class="col-md-6">
            <label class="form-label small fw-bold text-dark mb-1">Date</label>
            <input type="date" v-model="form.date" class="form-control form-control-custom">
          </div>
          
          <div class="col-md-6">
            <label class="form-label small fw-bold text-dark mb-1">No. STB</label>
            <input type="text" v-model="form.stbNo" class="form-control form-control-custom">
          </div>
          <div class="col-md-6">
            <label class="form-label small fw-bold text-dark mb-1">CM No.</label>
            <input type="text" v-model="form.cmNo" class="form-control form-control-custom">
          </div>
        </div>

        <!-- Section: Input Tabel Barang -->
        <div class="border rounded-4 p-3 bg-light bg-opacity-50 mb-4">
          <div class="d-flex align-items-center gap-2 mb-3 text-secondary">
            <i class="bi bi-cart-fill text-primary"></i>
            <span class="fw-semibold small">Pilih Barang yang Ingin Dikembalikan</span>
          </div>

          <!-- Tabel Responsif -->
          <div class="table-responsive rounded-3 shadow-sm bg-white border mb-3">
            <table class="table table-borderless align-middle mb-0 text-center">
              <thead>
                <tr class="bg-primary text-white" style="font-size: 0.85rem;">
                  <th style="width: 50px;">No</th>
                  <th class="text-start" style="min-width: 180px;">Nama Barang</th>
                  <th style="width: 120px;">Lot No</th>
                  <th style="width: 75px;">Jumlah</th>
                  <th style="width: 75px;">UoM</th>
                  <th class="text-start" style="min-width: 160px;">Keterangan</th>
                  <th style="width: 45px;"></th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="(item, index) in form.items" :key="index" class="border-bottom">
                  <td class="fw-bold text-muted small">{{ index + 1 }}.</td>
                  <td>
                    <input type="text" v-model="item.name" class="form-control form-control-sm border-secondary-subtle" placeholder="Masukkan nama barang...">
                  </td>
                  <td>
                    <input type="text" v-model="item.qty" class="form-control form-control-sm text-center border-secondary-subtle" placeholder="...">
                  </td>
                  <td>
                    <input type="text" v-model="item.uom" class="form-control form-control-sm text-center border-secondary-subtle" placeholder="...">
                  </td>
                  <td>
                    <input type="text" v-model="item.lot" class="form-control form-control-sm text-center border-secondary-subtle" placeholder="...">
                  </td>
                  <td>
                    <input type="text" v-model="item.note" class="form-control form-control-sm border-secondary-subtle" placeholder="Tulis keterangan...">
                  </td>
                  <td>
                    <!-- Tombol Hapus Baris -->
                    <button 
                      type="button" 
                      class="btn btn-link text-danger p-0 border-0" 
                      @click="removeItem(index)"
                      v-if="form.items.length > 1"
                    >
                      <i class="bi bi-x-circle-fill fs-5"></i>
                    </button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- Tombol Tambah Baris -->
          <button 
            type="button" 
            class="btn btn-primary btn-sm rounded-pill px-3 fw-medium mb-3 shadow-sm"
            @click="addItem"
          >
            + Tambah Baris Barang
          </button>

          <!-- Input Catatan/Note Tambahan -->
          <div class="mt-2">
            <label class="form-label small fw-bold text-dark mb-1">Masukkan Note/Catatan</label>
            <textarea 
              v-model="form.generalNote" 
              class="form-control form-control-custom" 
              rows="4" 
              placeholder="Masukkan catatan..."
            ></textarea>
          </div>
        </div>

        <!-- Tombol Aksi di Pojok Kanan Bawah -->
        <div class="d-flex justify-content-end gap-3 mt-4">
          <button type="button" class="btn btn-primary px-4 py-2 rounded-3 fw-bold shadow-sm" @click="handleSubmit">
            Create
          </button>
        </div>

      </div>
      </Transition>
    </div>
  </div>
</template>

<style scoped>
.form-control-custom {
  border: 1px solid #ced4da;
  border-radius: 8px;
  padding: 0.6rem 0.8rem;
  font-size: 0.9rem;
  transition: all 0.2s ease-in-out;
}

.form-control-custom:focus {
  border-color: #0d6efd;
  box-shadow: 0 0 0 0.2rem rgba(13, 110, 253, 0.15);
}

.btn-light {
  background-color: #f8f9fa;
}

.rounded-4 {
  border-radius: 1rem !important;
}

.transition-all {
  transition: all 0.2s ease;
}

.popup-enter-active {
  transition: all .35s ease;
}

.popup-enter-from {
  opacity: 0;
  transform: translateY(20px) scale(.96);
}

.popup-enter-to {
  opacity: 1;
  transform: translateY(0) scale(1);
}

.document-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 auto;
  white-space: nowrap;
  background: #0d6efd;
  color: white;
  padding: 6px 14px;
  border-radius: 999px;
}

</style>