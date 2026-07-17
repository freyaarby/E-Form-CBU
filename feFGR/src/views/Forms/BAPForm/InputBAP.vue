<script>
import HeaderForm from "../../../components/HeaderForm.vue";
import api from "../../../api/axios.js";

export default {
  name: "FormBAP",

  components: {
    HeaderForm,
  },

  data() {
    return {
      documentNo: "",

      form: {
        tanggal: "",
        costumerJob: "",
        bapNo: "",
        creditNo: "",
        bcNo: "",
        statusBarang: "",

        items: [
          {
            itemCode: "",
            namaBarang: "",
            lotNo: "",
            qty: "",
            uom: "",
            lokasi: "",
            keterangan: "",
          },
        ],
      },
    };
  },

  mounted() {
    this.loadDocumentNumber();
  },

  methods: {
    addItem() {
      this.form.items.push({
        itemCode: "",
        namaBarang: "",
        lotNo: "",
        qty: "",
        uom: "",
        lokasi: "",
        keterangan: "",
      });
    },

    removeItem(index) {
      this.form.items.splice(index, 1);
    },

    async loadDocumentNumber() {
      try {
        const res = await api.get("/form-bap/next-number");
        this.documentNo = res.data.documentNo;
      } catch (err) {
        console.error("Gagal mengambil nomor dokumen", err);
      }
    },

    async handleSubmit() {
      const yakin = confirm("Apakah anda yakin akan membuat Form BAP?");

      if (!yakin) return;

      try {
        const payload = {
          tanggal: this.form.tanggal,
          costumerJob: this.form.costumerJob,
          bapNo: this.form.bapNo,
          creditNo: this.form.creditNo,
          bcNo: this.form.bcNo,
          statusBarang: this.form.statusBarang,
          items: this.form.items,
        };

        console.log(payload);

        const response = await api.post("/form-bap", payload);

        alert("Form BAP berhasil dibuat!");

        console.log(response.data);

        this.resetForm();

        await this.loadDocumentNumber();

      } catch (err) {
        console.error(err);

        if (err.response) {
          console.log(err.response.data);
        }

        alert("Gagal menyimpan data.");
      }
    },

    resetForm() {
      this.form = {
        tanggal: "",
        costumerJob: "",
        bapNo: "",
        creditNo: "",
        bcNo: "",
        statusBarang: "",

        items: [
          {
            itemCode: "",
            namaBarang: "",
            lotNo: "",
            qty: "",
            uom: "",
            lokasi: "",
            keterangan: "",
          },
        ],
      };
    },
  },
};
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
          <h4 class="fw-bold mb-0 text-dark">Berita Acara Pemeriksaan Barang (BAP)</h4>
          <span class="document-badge" style="font-size: 0.75rem;">
            {{ documentNo }}
          </span>
        </div>

        <!-- Section: Input Text Utama -->
        <div class="row g-3 mb-4">
          <div class="col-12">
            <label class="form-label small fw-bold text-dark mb-1">Masukkan Tanggal</label>
            <input type="date" v-model="form.date" class="form-control form-control-custom">
          </div>

          <div class="col-12">
            <label class="form-label small fw-bold text-dark mb-1">Masukkan Costumer Job</label>
            <input 
              type="text" 
              v-model="form.costumerjob" 
              class="form-control form-control-custom" 
              placeholder="Masukkan Costumer Job..."
            >
          </div>

          <!-- Baris Grid untuk Metadata Tambahan -->
          <div class="col-md-6">
            <label class="form-label small fw-bold text-dark mb-1">No. BAP</label>
            <input type="text" v-model="form.bapNo" class="form-control form-control-custom">
          </div>
          <div class="col-md-6">
            <label class="form-label small fw-bold text-dark mb-1">No. Credit Memo</label>
            <input type="text" v-model="form.creditNo" class="form-control form-control-custom">
          </div>
          
          <div class="col-md-6">
            <label class="form-label small fw-bold text-dark mb-1">No. BC/ADJ</label>
            <input type="text" v-model="form.bcNo" class="form-control form-control-custom">
          </div>

          <!-- DROP DOWN -->
          <div class="col-md-6">
            <label class="form-label small fw-bold text-dark mb-1">Status Barang</label>
              <select v-model="form.statusBarang" class="form-select form-control-custom">
                <option disabled value=""> --- Pilih Status Barang --- </option>
                <option value="Kerusakan Barang">Kerusakan Barang</option>
                <option value="Kehilangan Barang">Kehilangan Barang</option>
                <option value="Perpindahan Barang">Perpindahan Barang</option>
                <option value="Lainnya">Lainnya</option>
              </select>
          
          </div>
        </div>

        <!-- Section: Input Tabel Barang -->
        <div class="border rounded-4 p-3 bg-light bg-opacity-50 mb-4">
          <div class="d-flex align-items-center gap-2 mb-3 text-secondary">
            <i class="bi bi-cart-fill text-primary"></i>
            <span class="fw-semibold small">Pilih Barang yang Telah Diperiksa</span>
          </div>

          <!-- Tabel -->
          <div class="table-responsive rounded-3 shadow-sm bg-white border mb-3">
            <table class="table table-borderless align-middle mb-0 text-center">
              <thead>
                <tr class="bg-primary text-white" style="font-size: 0.85rem;">
                  <th class="text-center" style="width: 120px;">Item Code</th>
                  <th class="text-center" style="min-width: 180px;">Nama Barang</th>
                  <th class="text-center" style="width: 120px;">Lot No</th>
                  <th class="text-center" style="width: 120px;">Qty</th>
                  <th class="text-center" style="width: 120px;">UoM</th>
                  <th class="text-center" style="min-width: 160px;">Lokasi</th>
                  <th class="text-center" style="min-width: 160px;">Keterangan</th>
                </tr>

              </thead>
              <tbody>
  <tr
    v-for="(item, index) in form.items"
    :key="index"
    class="border-bottom"
  >
    <!-- Item Code -->
    <td>
      <input
        type="text"
        v-model="item.itemCode"
        class="form-control form-control-sm"
        placeholder="Item Code"
      />
    </td>

    <!-- Nama Barang -->
    <td>
      <input
        type="text"
        v-model="item.namaBarang"
        class="form-control form-control-sm"
        placeholder="Masukkan nama barang..."
      />
    </td>

    <!-- Lot / Expired Date -->
    <td>
      <input
        type="date"
        v-model="item.lotNo"
        class="form-control form-control-sm"
      />
    </td>

    <!-- Qty -->
    <td>
      <input
        type="number"
        min="0"
        v-model.number="item.qty"
        class="form-control form-control-sm text-center"
        placeholder="0"
      />
    </td>

    <!-- UOM -->
    <td>
      <input
        type="text"
        v-model="item.uom"
        class="form-control form-control-sm text-center"
        placeholder="PCS"
      />
    </td>

    <!-- Lokasi -->
    <td>
      <input
        type="text"
        v-model="item.lokasi"
        class="form-control form-control-sm"
        placeholder="Lokasi"
      />
    </td>

    <!-- Keterangan -->
    <td>
      <input
        type="text"
        v-model="item.keterangan"
        class="form-control form-control-sm"
        placeholder="Keterangan"
      />
    </td>

    <!-- Hapus -->
    <td>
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
            <label class="form-label small fw-bold text-dark mb-1">Total</label>
            <textarea 
              v-model="form.generalNote" 
              class="form-control form-control-custom" 
              rows="2" 
              placeholder="Masukkan total..."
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

.table thead th {
  text-align: center;
  vertical-align: middle;
  padding-left: 0;
  padding-right: 0;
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