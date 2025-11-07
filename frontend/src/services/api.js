import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  paramsSerializer: {
    indexes: null // This makes axios send array params as ?key=val1&key=val2
  }
})

export default {
  async getExpenses(filters = {}) {
    const params = {}
    if (filters.vendors?.length) {
      params.vendor_id = filters.vendors
    }
    if (filters.glAccounts?.length) {
      params.gl_account = filters.glAccounts
    }
    const { data } = await api.get('/expenses', { params })
    return data
  },

  async getExpensesByVendor(filters = {}) {
    const params = {}
    if (filters.vendors?.length) {
      params.vendor_id = filters.vendors
    }
    if (filters.glAccounts?.length) {
      params.gl_account = filters.glAccounts
    }
    const { data } = await api.get('/expenses/by-vendor', { params })
    return data
  },

  async getExpensesByMonth(filters = {}) {
    const params = {}
    if (filters.vendors?.length) {
      params.vendor_id = filters.vendors
    }
    if (filters.glAccounts?.length) {
      params.gl_account = filters.glAccounts
    }
    const { data } = await api.get('/expenses/by-month', { params })
    return data
  },

  async getVendors() {
    const { data } = await api.get('/vendors')
    return data
  },

  async getGLAccounts() {
    const { data } = await api.get('/gl-accounts')
    return data
  },

  async triggerLongTask() {
    const { data } = await api.post('/long-task')
    return data
  }
}
