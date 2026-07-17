<script>
import HeaderForm from "../../../components/HeaderForm.vue";
import api from "../../../api/axios.js";

export default {
  name: 'PreviewGoodReturn',
  components: {
    HeaderForm
  },
  data() {
    return {
      documentNo: "",
      detail: {
        company: '',
        invoiceNo: '',
        outlet: '',
        reffNo: '',
        date: '',
        stbNo: '',
        cmNo: '',
        generalNote: '',
        status: 'Pending',
        items: []
      },
      maxRows: 10,
      isLoading: true
    }
  },
  computed: {
    dummyRowsCount() {
      const currentLength = this.detail.items ? this.detail.items.length : 0;
      return Math.max(0, this.maxRows - currentLength);
    }
  },
  mounted() {
    this.documentNo = this.$route.params.id || "";
    this.fetchDetailData();
  },
  methods: {
    async fetchDetailData() {
      try {
        this.isLoading = true;
        // Panggil API ke backend
        const response = await api.get(`/good-return/${this.documentNo}`);
        console.log("Cek data dari backend:", response.data); 

        if (response.data && response.data.data) {
          this.detail = response.data.data;
        } else {
          this.detail = response.data;
        }

        if (!this.detail.items) {
          this.detail.items = [];
        }

      } catch (error) {
        console.error("Gagal memuat data preview:", error);
        alert(`Gagal memuat data dokumen nomor: ${this.documentNo}`);
      } finally {
        this.isLoading = false;
      }
    },

    async handleApprove() {
      const yakin = confirm("Apakah anda yakin ingin menyetujui (Approve) dokumen ini?");
      if (!yakin) return;

      try {
        await api.post(`/good-return/${this.documentNo}/approve`);
        alert("Dokumen berhasil di-approve!");
        this.$router.push({ name: 'PrintGoodReturn', params: { id: this.documentNo } });
      } catch (error) {
        console.error("Gagal approve:", error);
        alert("Gagal menyetujui dokumen!");
      }
    },

    goBack() {
      this.$router.go(-1);
    }
  }
}
</script>

<template>
  <div class="container-fluid py-4 bg-light min-vh-100">
    <div class="w-100 min-vh-100 d-flex flex-column">
      
      <HeaderForm />

      <div class="bg-white p-4 p-md-5 rounded-4 shadow-sm border-0 position-relative mx-auto w-100" style="max-width: 1100px;">
        <div v-if="isLoading" class="text-center py-5">
          <div class="spinner-border text-primary" role="status"></div>
          <p class="text-muted mt-2">Memuat data preview...</p>
        </div>

        <div v-else>
          
          <!-- STATUS BADGE -->
          <div class="d-flex justify-content-end gap-2 align-items-center mb-3">
            <span class="badge bg-warning text-dark px-3 py-1.5 rounded-pill fw-bold">Status: {{ detail.status }}</span>
          </div>

          <!-- AREA LAYOUT FORM -->
          <div class="preview-paper-border p-4 text-dark bg-white">
            
            <!-- HEADER FORM -->
            <div class="row align-items-start mb-3">
              <!-- Kiri: Judul & Pilihan Perusahaan -->
              <div class="col-7">
                <h4 class="fw-bold m-0 text-black">GOOD RETURN FORM <span class="fs-6 fw-normal text-muted">(FRM/SSG.AC/010/001)</span></h4>
                
                <div class="mt-3">
                  <!-- Baris Perusahaan 1 -->
                  <div class="d-flex align-items-center gap-2 mb-2">
                    <div class="comp-box border border-dark text-center fw-bold">
                      {{ detail.company === 'Cahaya Boga Utama' ? '✓' : '' }}
                    </div>
                    <span class="fw-bold text-black" style="font-size: 1.05rem;">CAHAYA BOGA UTAMA</span>
                    <span class="ms-3 text-muted small">No Inv :</span>
                    <span class="border-bottom border-dark flex-grow-1 px-2 text-dark fw-semibold minimal-line">
                      {{ detail.company === 'Cahaya Boga Utama' ? detail.invoiceNo : '' }}
                    </span>
                  </div>
                  
                  <!-- Baris Perusahaan 2 -->
                  <div class="d-flex align-items-center gap-2">
                    <div class="comp-box border border-dark text-center fw-bold">
                      {{ detail.company === 'Sunshine Food & Co' ? '✓' : '' }}
                    </div>
                    <span class="fw-bold text-black" style="font-size: 1.05rem;">SUNSHINE FOOD & CO</span>
                    <span class="ms-4 text-muted small">No Inv :</span>
                    <span class="border-bottom border-dark flex-grow-1 px-2 text-dark fw-semibold minimal-line">
                      {{ detail.company === 'Sunshine Food & Co' ? detail.invoiceNo : '' }}
                    </span>
                  </div>
                </div>

                <div class="mt-3 d-flex align-items-center">
                  <span class="fw-bold text-black me-2" style="font-size: 1.1rem;">Outlet :</span>
                  <span class="fw-bold text-dark border-bottom border-dark px-2 flex-grow-1 minimal-line">{{ detail.outlet || '-' }}</span>
                </div>
              </div>

              <!-- Kanan: Meta Info Urutan Dokumen -->
              <div class="col-5">
                <table class="w-100 meta-table-preview">
                  <tr>
                    <td style="width: 30%;" class="fw-bold text-black">No Reff</td>
                    <td style="width: 5%;">:</td>
                    <td class="border-bottom border-dark fw-bold text-primary font-monospace">{{ documentNo }}</td>
                  </tr>
                  <tr>
                    <td class="fw-bold text-black">No STB</td>
                    <td>:</td>
                    <td class="border-bottom border-dark">{{ detail.stbNo || '-' }}</td>
                  </tr>
                  <tr>
                    <td class="fw-bold text-black">Date</td>
                    <td>:</td>
                    <td class="border-bottom border-dark">{{ detail.date || '-' }}</td>
                  </tr>
                  <tr>
                    <td class="fw-bold text-black">CM No</td>
                    <td>:</td>
                    <td class="border-bottom border-dark">{{ detail.cmNo || '-' }}</td>
                  </tr>
                </table>
              </div>
            </div>

            <!-- TABLE BARANG -->
            <div class="table-responsive border border-dark mb-3">
              <table class="table table-bordered border-dark align-middle mb-0 text-center table-preview-layout">
                <thead>
                  <tr class="fw-bold text-black border-bottom border-dark bg-light bg-opacity-70">
                    <th style="width: 5%;">No</th>
                    <th style="width: 45%;" class="text-start">Nama Barang</th>
                    <th style="width: 10%;">Jumlah</th>
                    <th style="width: 10%;">UoM</th>
                    <th style="width: 12%;">Lot No</th>
                    <th style="width: 18%;" class="text-start">Keterangan</th>
                  </tr>
                </thead>
                <tbody>
                  <!-- Loop Barang Asli -->
                  <tr v-for="(item, index) in detail.items" :key="'item-' + index">
                    <td>{{ index + 1 }}</td>
                    <td class="text-start fw-semibold text-black">{{ item.name }}</td>
                    <td class="fw-bold">{{ item.qty }}</td>
                    <td>{{ item.uom }}</td>
                    <td class="font-monospace text-muted small">{{ item.lot || '-' }}</td>
                    <td class="text-start small text-muted">{{ item.note || '-' }}</td>
                  </tr>
                  
                  <!-- Loop Baris Kosong Tambahan (Dummy Rows) -->
                  <tr v-for="n in dummyRowsCount" :key="'dummy-' + n" class="dummy-row-preview">
                    <td>{{ detail.items.length + n }}</td>
                    <td>&nbsp;</td>
                    <td>&nbsp;</td>
                    <td>&nbsp;</td>
                    <td>&nbsp;</td>
                    <td>&nbsp;</td>
                  </tr>
                </tbody>
              </table>
            </div>

            <!-- NOTE SECTION -->
            <div class="border border-dark p-2 mb-4" style="min-height: 70px;">
              <div class="fw-bold small text-black mb-1">Note :</div>
              <div class="small ps-1 text-secondary" style="white-space: pre-line;">{{ detail.generalNote || '-' }}</div>
            </div>

            <!-- SIGNATURE SECTION (Preview Tanda Tangan Mandor/Driver) -->
            <div class="row text-center mt-4">
              <div class="col-3">
                <div class="fw-bold small text-black mb-4">Driver</div>
                <div class="preview-sig-box border border-dark mx-auto"></div>
              </div>
              <div class="col-3">
                <div class="fw-bold small text-black mb-4">Received By Warehouse</div>
                <div class="preview-sig-box border border-dark mx-auto"></div>
              </div>
              <div class="col-3">
                <div class="fw-bold small text-black mb-4">Accounting Admin</div>
                <div class="preview-sig-box border border-dark mx-auto"></div>
              </div>
              <div class="col-3">
                <div class="fw-bold small text-black mb-4">Inventory</div>
                <div class="preview-sig-box border border-dark mx-auto"></div>
              </div>
            </div>

          </div>

          <!-- PANEL ACTION BUTTON -->
          <div class="d-flex justify-content-between gap-3 mt-4 pt-3 border-top">
            <button type="button" class="btn btn-outline-secondary px-4 py-2 rounded-3 fw-medium" @click="goBack">
              <i class="bi bi-x-circle"></i> Cancel
            </button>
            <button type="button" class="btn btn-success px-5 py-2 rounded-3 fw-bold shadow-sm" @click="handleApprove">
              <i class="bi bi-check-circle-fill me-1"></i> Approve Form
            </button>
          </div>

        </div>

      </div>
    </div>
  </div>
</template>

<style scoped>
.preview-paper-border {
  border: 2px dashed #9ec5fe;
  background-color: #ffffff;
}

.comp-box {
  width: 22px;
  height: 22px;
  line-height: 18px;
  font-size: 14px;
  display: inline-block;
}

.minimal-line {
  min-height: 24px;
  display: inline-block;
}

.meta-table-preview tr td {
  padding: 5px 0;
  font-size: 0.95rem;
}

.table-preview-layout th, 
.table-preview-layout td {
  padding: 6px !important;
  font-size: 0.9rem;
}

.dummy-row-preview td {
  color: #e9ecef !important; 
}

.preview-sig-box {
  width: 120px;
  height: 55px;
  background-color: #f8f9fa;
}

.rounded-4 {
  border-radius: 1rem !important;
}
</style>