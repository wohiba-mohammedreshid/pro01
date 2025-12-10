import React from 'react'
import { Routes, Route, Link } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import Items from './pages/Items'
import ItemDetail from './pages/ItemDetail'

export default function App(){
  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="bg-white shadow p-4">
        <div className="container mx-auto flex gap-4">
          <Link to="/" className="font-bold">Inventory</Link>
          <Link to="/items">Items</Link>
        </div>
      </nav>
      <main className="container mx-auto p-6">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/items" element={<Items/>} />
          <Route path="/items/:id" element={<ItemDetail/>} />
        </Routes>
      </main>
    </div>
  )
}
