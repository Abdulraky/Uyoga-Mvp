import React, { useState, useEffect } from 'react';
import { getProductionCycles } from '../services/api';
import { Link } from 'react-router-dom';

export default function Dashboard() {
  const [cycles, setCycles] = useState([]);
  const [loading, setLoading] = useState(true);
  const [metrics, setMetrics] = useState({
    activeCycles: 0,
    totalCost: 0,
    totalRevenue: 0,
    totalProfit: 0
  });
  const userId = 1; // TODO: Get from auth context

  useEffect(() => {
    fetchCycles();
  }, []);

  const fetchCycles = async () => {
    try {
      const response = await getProductionCycles(userId);
      const cycleData = response.data;
      setCycles(cycleData);
      
      // Calculate metrics
      const active = cycleData.filter(c => c.status === 'running').length;
      const totalCost = cycleData.reduce((sum, c) => sum + (c.total_cost || 0), 0);
      const totalRevenue = cycleData.reduce((sum, c) => sum + (c.total_revenue || 0), 0);
      const totalProfit = totalRevenue - totalCost;
      
      setMetrics({
        activeCycles: active,
        totalCost,
        totalRevenue,
        totalProfit
      });
    } catch (err) {
      console.error('Failed to load cycles', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="dashboard">
      <h2>📊 Your Dashboard</h2>
      
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '2rem', marginBottom: '2rem' }}>
        <div className="card">
          <h3>Active Cycles</h3>
          <p style={{ fontSize: '2.5rem', fontWeight: 'bold', color: '#0E4C36' }}>
            {loading ? '-' : metrics.activeCycles}
          </p>
          <p style={{ fontSize: '0.85rem', color: '#888' }}>Running now</p>
        </div>
        <div className="card">
          <h3>Total Production Cycles</h3>
          <p style={{ fontSize: '2.5rem', fontWeight: 'bold', color: '#0E4C36' }}>
            {loading ? '-' : cycles.length}
          </p>
          <p style={{ fontSize: '0.85rem', color: '#888' }}>All time</p>
        </div>
        <div className="card">
          <h3>Total Investment</h3>
          <p style={{ fontSize: '1.8rem', fontWeight: 'bold', color: '#d32f2f' }}>
            {loading ? '-' : `${metrics.totalCost.toFixed(0)} KES`}
          </p>
          <p style={{ fontSize: '0.85rem', color: '#888' }}>Total costs</p>
        </div>
        <div className="card">
          <h3>Total Revenue</h3>
          <p style={{ fontSize: '1.8rem', fontWeight: 'bold', color: '#388e3c' }}>
            {loading ? '-' : `${metrics.totalRevenue.toFixed(0)} KES`}
          </p>
          <p style={{ fontSize: '0.85rem', color: '#888' }}>From harvests</p>
        </div>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '2rem', marginBottom: '2rem' }}>
        <div className="card" style={{ background: metrics.totalProfit >= 0 ? '#e8f5e9' : '#ffebee' }}>
          <h3>Net Profit/Loss</h3>
          <p style={{ fontSize: '2rem', fontWeight: 'bold', color: metrics.totalProfit >= 0 ? '#388e3c' : '#d32f2f' }}>
            {loading ? '-' : `${metrics.totalProfit.toFixed(0)} KES`}
          </p>
          <p style={{ fontSize: '0.85rem', color: '#888' }}>Revenue - Costs</p>
        </div>
        <div className="card">
          <Link to="/production-cycles" style={{ textDecoration: 'none', color: 'inherit' }}>
            <h3>📋 My Production Cycles</h3>
            <p style={{ fontSize: '1rem', color: '#0E4C36', marginTop: '1rem' }}>
              View all cycles, inventory, and harvest logs →
            </p>
          </Link>
        </div>
      </div>

      <div className="card">
        <h3>Recent Activity</h3>
        <div style={{ marginTop: '1rem' }}>
          <div style={{ padding: '1rem', borderBottom: '1px solid #eee' }}>
            <p><strong>Crop Health Check</strong> - Oyster Mushroom Batch #2</p>
            <p style={{ fontSize: '0.85rem', color: '#888' }}>Temperature: 25°C, Humidity: 82% - Healthy ✓</p>
          </div>
          <div style={{ padding: '1rem', borderBottom: '1px solid #eee' }}>
            <p><strong>Expert Consultation Request</strong> - Disease Management</p>
            <p style={{ fontSize: '0.85rem', color: '#888' }}>Assigned to Dr. Grace Omondi</p>
          </div>
          <div style={{ padding: '1rem' }}>
            <p><strong>Handbook Downloaded</strong> - Pest & Disease Management</p>
            <p style={{ fontSize: '0.85rem', color: '#888' }}>Downloaded 2 days ago</p>
          </div>
        </div>
      </div>
    </div>
  );
}
