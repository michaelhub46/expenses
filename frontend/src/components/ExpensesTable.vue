<template>
  <v-container fluid>
    <v-card>
      <v-card-title>
        <h2>All Expenses</h2>
      </v-card-title>
      <v-card-text>
        <v-data-table
          :headers="headers"
          :items="expenses"
          :items-per-page="15"
          class="elevation-1"
        >
          <template v-slot:item.amount="{ item }">
            €{{ item.amount.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) }}
          </template>
        </v-data-table>
      </v-card-text>
    </v-card>
  </v-container>
</template>

<script setup>
const headers = [
  { title: 'Year', key: 'year', sortable: true },
  { title: 'Month', key: 'month', sortable: true },
  { title: 'Vendor', key: 'vendor_name', sortable: true },
  { title: 'GL Account', key: 'gl_account', sortable: true },
  { title: 'Amount', key: 'amount', sortable: true, align: 'end' }
]

defineProps({
  expenses: {
    type: Array,
    default: () => []
  }
})
</script>
