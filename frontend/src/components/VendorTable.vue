<template>
  <v-container fluid>
    <v-card>
      <v-card-title>
        <h2>Expenses by Vendor</h2>
      </v-card-title>
      <v-card-text>
        <v-data-table
          :headers="headers"
          :items="expenses"
          :items-per-page="10"
          class="elevation-1"
        >
          <template v-slot:item.total_amount="{ item }">
            €{{ item.total_amount.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) }}
          </template>
        </v-data-table>
      </v-card-text>
    </v-card>
  </v-container>
</template>

<script setup>
const headers = [
  { title: 'Vendor', key: 'vendor_name', sortable: true },
  { title: 'Total Amount', key: 'total_amount', sortable: true, align: 'end' }
]

defineProps({
  expenses: {
    type: Array,
    default: () => []
  }
})
</script>
