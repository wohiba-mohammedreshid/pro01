import React, {useEffect, useState} from 'react'
import { useParams } from 'react-router-dom'
import axios from 'axios'
import { MapContainer, TileLayer, Marker } from 'react-leaflet'
import 'leaflet/dist/leaflet.css'

export default function ItemDetail(){
  const { id } = useParams()
  const [item, setItem] = useState(null)
  const [events, setEvents] = useState([])

  useEffect(()=>{
    axios.get('/api/v1/items/'+id).then(r=>setItem(r.data))
    axios.get('/api/v1/items/'+id+'/events').then(r=>setEvents(r.data || []))
  },[id])

  const coords = events.map(e=> [e.raw?.gateway_lat || 0, e.raw?.gateway_lon || 0]).filter(c=>c[0]!==0)

  return (
    <div>
      <h1 className="text-2xl font-bold mb-4">Item detail</h1>
      {item && (
        <div className="mb-4 bg-white p-4 shadow rounded">
          <div><strong>{item.name}</strong> ({item.sku})</div>
          <div>Quantity: {item.quantity}</div>
          <div>Last seen: {item.last_seen_at || '-'}</div>
        </div>
      )}
      <div className="bg-white p-4 shadow rounded">
        <h2 className="font-bold mb-2">Location map</h2>
        {coords.length ? (
          <MapContainer center={coords[0]} zoom={18} style={{height:400}}>
            <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
            {coords.map((c,i)=> <Marker key={i} position={c} />)}
          </MapContainer>
        ) : <div>No coordinates available</div>}
      </div>
    </div>
  )
}
