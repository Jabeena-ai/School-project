const API = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'

async function request(path, options = {}) {
  const response = await fetch(`${API}${path}`, { ...options, headers: { 'Content-Type': 'application/json', ...options.headers } })
  if (!response.ok) {
    const error = await response.json().catch(() => ({}))
    throw new Error(error.detail || 'Could not complete the request')
  }
  return response.status === 204 ? null : response.json()
}

export const studentService = {
  list: (search = '', grade = '') => request(`/students?${new URLSearchParams({ search, grade })}`),
  get: (id) => request(`/students/${id}`),
  create: (student) => request('/students', { method: 'POST', body: JSON.stringify(student) }),
  update: (id, student) => request(`/students/${id}`, { method: 'PUT', body: JSON.stringify(student) }),
  remove: (id) => request(`/students/${id}`, { method: 'DELETE' }),
}
