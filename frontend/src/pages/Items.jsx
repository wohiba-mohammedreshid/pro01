import React, {useEffect, useState} from 'react'
import axios from 'axios'
import { Link } from 'react-router-dom'

export default function Items(){
  const [items, setItems] = useState([])
  useEffect(()=>{
    axios.get('/api/v1/items').then(r=>setItems(r.data || []))
  },[])
  return (
    <div>
      <h1 className="text-2xl font-bold mb-4">Items</h1>
      <table className="min-w-full bg-white">
        <thead>
          <tr>
            <th className="py-2">SKU</th>
            <th>Name</th>
            <th>Quantity</th>
            <th>Last seen</th>
            <th>Location</th>
          </tr>
        </thead>
        <tbody>
          {items.map(it=> (
            <tr key={it.id} className="border-t">
              <td className="py-2"><Link to={'/items/'+it.id}>{it.sku}</Link></td>
              <td>{it.name}</td>
              <td>{it.quantity}</td>
              <td>{it.last_seen_at || '-'}</td>
              <td>{it.last_seen_location || '-'}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
