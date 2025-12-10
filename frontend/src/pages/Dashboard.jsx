import React from 'react'
export default function Dashboard(){
  return (
    <div>
      <h1 className="text-2xl font-bold mb-4">Dashboard</h1>
      <div className="grid grid-cols-3 gap-4">
        <div className="p-4 bg-white shadow rounded">Total items: 10</div>
        <div className="p-4 bg-white shadow rounded">Low stock: 2</div>
        <div className="p-4 bg-white shadow rounded">Active alerts: 0</div>
      </div>
    </div>
  )
}
