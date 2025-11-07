<template>
  <v-app>
    <v-app-bar color="primary" prominent>
      <v-app-bar-title>
        <v-icon icon="mdi-cash-multiple" class="mr-2"></v-icon>
        Expenses Tracker 2024
      </v-app-bar-title>
    </v-app-bar>

    <v-main>
      <v-container fluid>
        <!-- Filters -->
        <v-card class="mb-4">
          <v-card-title>Filters</v-card-title>
          <v-card-text>
            <v-row>
              <v-col cols="12" md="5">
                <v-autocomplete
                  v-model="selectedVendors"
                  :items="vendors"
                  item-title="name"
                  item-value="id"
                  label="Vendor"
                  multiple
                  chips
                  closable-chips
                  clearable
                  :loading="loading"
                ></v-autocomplete>
              </v-col>
              <v-col cols="12" md="5">
                <v-autocomplete
                  v-model="selectedGLAccounts"
                  :items="glAccounts"
                  label="GL Account"
                  multiple
                  chips
                  closable-chips
                  clearable
                  :loading="loading"
                ></v-autocomplete>
              </v-col>
              <v-col cols="12" md="2" class="d-flex align-center">
                <v-btn 
                  color="primary" 
                  @click="applyFilters"
                  :loading="loading"
                  block
                >
                  Apply Filters
                </v-btn>
              </v-col>
            </v-row>
          </v-card-text>
        </v-card>

        <!-- Chart -->
        <ExpensesChart :expenses="monthlyExpenses" />

        <!-- Vendor Summary Table -->
        <VendorTable :expenses="vendorExpenses" />

        <!-- Raw Data Table -->
        <ExpensesTable :expenses="allExpenses" />
      </v-container>
    </v-main>

    <v-snackbar v-model="snackbar.show" :color="snackbar.color">
      {{ snackbar.message }}
      <template v-slot:actions>
        <v-btn variant="text" @click="snackbar.show = false">Close</v-btn>
      </template>
    </v-snackbar>
  </v-app>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from './services/api'
import ExpensesChart from './components/ExpensesChart.vue'
import VendorTable from './components/VendorTable.vue'
import ExpensesTable from './components/ExpensesTable.vue'

const loading = ref(false)
const vendors = ref([])
const glAccounts = ref([])
const selectedVendors = ref([])
const selectedGLAccounts = ref([])
const allExpenses = ref([])
const vendorExpenses = ref([])
const monthlyExpenses = ref([])
const snackbar = ref({
  show: false,
  message: '',
  color: 'success'
})

const showMessage = (message, color = 'success') => {
  snackbar.value = { show: true, message, color }
}

const loadFilterOptions = async () => {
  try {
    const [vendorsData, glAccountsData] = await Promise.all([
      api.getVendors(),
      api.getGLAccounts()
    ])
    vendors.value = vendorsData
    glAccounts.value = glAccountsData
  } catch (error) {
    showMessage('Failed to load filter options', 'error')
    console.error('Error loading filters:', error)
  }
}

const loadData = async () => {
  loading.value = true
  try {
    const filters = {
      vendors: selectedVendors.value,
      glAccounts: selectedGLAccounts.value
    }

    const [expenses, byVendor, byMonth] = await Promise.all([
      api.getExpenses(filters),
      api.getExpensesByVendor(filters),
      api.getExpensesByMonth(filters)
    ])

    allExpenses.value = expenses
    vendorExpenses.value = byVendor
    monthlyExpenses.value = byMonth
  } catch (error) {
    showMessage('Failed to load expenses data', 'error')
    console.error('Error loading data:', error)
  } finally {
    loading.value = false
  }
}

const applyFilters = () => {
  loadData()
}

onMounted(async () => {
  await loadFilterOptions()
  await loadData()
})
</script>
