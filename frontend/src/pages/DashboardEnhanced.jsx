import React, { useState, useEffect, useRef } from 'react';
import { LineChart, Line, BarChart, Bar, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import html2pdf from 'html2pdf.js';
import './DashboardEnhanced.css';
import { useAuth } from '../App';

export default function DashboardEnhanced() {
  const { user } = useAuth();
  const [cycles, setCycles] = useState([]);
  const [loading, setLoading] = useState(true);
  const dashboardRef = useRef(null);

  useEffect(() => {
    fetchCycles();
  }, [user]);

  const generateSampleCycles = () => {
    return [
      {
        id: 1,
        cycle_number: 'C001',
        mushroom_type: 'Button Mushroom',
        status: 'completed',
        total_cost: 8500,
        total_revenue: 15200,
        expected_yield: 25,
        actual_yield: 29,
        created_at: '2025-10-15'
      },
      {
        id: 2,
        cycle_number: 'C002',
        mushroom_type: 'Oyster Mushroom',
        status: 'completed',
        total_cost: 7200,
        total_revenue: 14800,
        expected_yield: 30,
        actual_yield: 35,
        created_at: '2025-10-22'
      },
      {
        id: 3,
        cycle_number: 'C003',
        mushroom_type: 'Button Mushroom',
        status: 'running',
        total_cost: 8800,
        total_revenue: 9200,
        expected_yield: 28,
        actual_yield: 16,
        created_at: '2025-11-05'
      },
      {
        id: 4,
        cycle_number: 'C004',
        mushroom_type: 'Oyster Mushroom',
        status: 'running',
        total_cost: 7500,
        total_revenue: 8100,
        expected_yield: 32,
        actual_yield: 18,
        created_at: '2025-11-12'
      },
      {
        id: 5,
        cycle_number: 'C005',
        mushroom_type: 'Shiitake',
        status: 'planning',
        total_cost: 0,
        total_revenue: 0,
        expected_yield: 26,
        actual_yield: 0,
        created_at: '2025-11-20'
      },
      {
        id: 6,
        cycle_number: 'C006',
        mushroom_type: 'Oyster Mushroom',
        status: 'completed',
        total_cost: 7000,
        total_revenue: 16500,
        expected_yield: 35,
        actual_yield: 42,
        created_at: '2025-09-30'
      },
      {
        id: 7,
        cycle_number: 'C007',
        mushroom_type: 'Button Mushroom',
        status: 'completed',
        total_cost: 9200,
        total_revenue: 18900,
        expected_yield: 28,
        actual_yield: 32,
        created_at: '2025-09-15'
      },
      {
        id: 8,
        cycle_number: 'C008',
        mushroom_type: 'Shiitake',
        status: 'running',
        total_cost: 6800,
        total_revenue: 7500,
        expected_yield: 22,
        actual_yield: 14,
        created_at: '2025-11-18'
      }
    ];
  };

  const fetchCycles = async () => {
    try {
      // Use real user ID if logged in, fallback to 1 for demo
      const userId = user?.id || 1;
      const authToken = localStorage.getItem('authToken');
      
      const response = await fetch(`http://localhost:8000/api/production-cycles/farmer/${userId}`, {
        headers: authToken ? { 'Authorization': `Bearer ${authToken}` } : {}
      });
      
      if (response.ok) {
        const data = await response.json();
        setCycles(data.length > 0 ? data : generateSampleCycles());
      } else {
        setCycles(generateSampleCycles());
      }
    } catch (err) {
      console.log('Using sample data for dashboard demo');
      setCycles(generateSampleCycles());
    } finally {
      setLoading(false);
    }
  };

  // PDF Export function
  const exportPDF = () => {
    if (!dashboardRef.current) return;

    const element = dashboardRef.current;
    const opt = {
      margin: [10, 10, 10, 10],
      filename: `Uyoga-Farm-Report-${new Date().toISOString().split('T')[0]}.pdf`,
      image: { type: 'jpeg', quality: 0.98 },
      html2canvas: { scale: 2, logging: false },
      jsPDF: { orientation: 'landscape', unit: 'mm', format: 'a4' }
    };

    // Create a copy without buttons for PDF
    const clonedElement = element.cloneNode(true);
    const buttons = clonedElement.querySelectorAll('.quick-actions');
    buttons.forEach(btn => btn.style.display = 'none');

    html2pdf()
      .set(opt)
      .from(clonedElement)
      .save()
      .catch(err => console.error('PDF export failed:', err));
  };

  // Calculate metrics
  const activeCycles = cycles.filter(c => c.status === 'running').length;
  const totalInvestment = cycles.reduce((sum, c) => sum + (c.total_cost || 0), 0);
  const totalRevenue = cycles.reduce((sum, c) => sum + (c.total_revenue || 0), 0);
  const netProfit = totalRevenue - totalInvestment;
  const profitMargin = totalRevenue > 0 ? ((netProfit / totalRevenue) * 100).toFixed(1) : 0;
  const avgYieldImprovement = cycles.length > 0 
    ? ((cycles.reduce((sum, c) => sum + ((c.actual_yield - c.expected_yield) / c.expected_yield * 100), 0) / cycles.length).toFixed(1))
    : 0;

  // Chart data
  const costRevenueData = cycles.map(c => ({
    name: `Cycle ${c.cycle_number}`,
    Cost: c.total_cost,
    Revenue: c.total_revenue,
  }));

  const profitTrendData = cycles.map((c, idx) => ({
    name: `Cycle ${c.cycle_number}`,
    Profit: c.total_revenue - c.total_cost,
    cumulative: cycles.slice(0, idx + 1).reduce((sum, cyc) => sum + (cyc.total_revenue - cyc.total_cost), 0),
  }));

  const statusData = [
    { name: 'Completed', value: cycles.filter(c => c.status === 'completed').length, color: '#5EBB5E' },
    { name: 'Running', value: cycles.filter(c => c.status === 'running').length, color: '#F3A500' },
    { name: 'Planning', value: cycles.filter(c => c.status === 'planning').length, color: '#8B6F47' },
  ];

  // Recent activity
  const recentActivity = [
    { action: 'Harvest logged', cycle: 'Cycle 4', time: '2 hours ago', icon: '🌾' },
    { action: 'Inventory added', cycle: 'Cycle 4', time: '5 hours ago', icon: '📦' },
    { action: 'Cycle completed', cycle: 'Cycle 2', time: '1 day ago', icon: '✅' },
    { action: 'New cycle started', cycle: 'Cycle 3', time: '3 days ago', icon: '🌱' },
    { action: 'Payment received', cycle: 'Cycle 2', time: '4 days ago', icon: '💰' },
  ];

  if (loading) {
    return <div className="dashboard-loading">Loading your farm data...</div>;
  }

  return (
    <div className="dashboard-enhanced" ref={dashboardRef}>
      {/* Header with Quick Actions */}
      <div className="dashboard-header">
        <div className="header-content">
          <h1>🌱 Farm Dashboard</h1>
          <p className="subtitle">Monitor your mushroom production at a glance</p>
        </div>
        <div className="quick-actions">
          <button className="btn-primary">+ New Cycle</button>
          <button className="btn-secondary" onClick={exportPDF}>📊 Download PDF Report</button>
        </div>
      </div>

      {/* Key Metrics Cards */}
      <div className="metrics-grid">
        <div className="metric-card metric-active">
          <div className="metric-icon">🔄</div>
          <div className="metric-content">
            <p className="metric-label">Active Cycles</p>
            <h2 className="metric-value">{activeCycles}</h2>
            <p className="metric-detail">Currently producing</p>
          </div>
        </div>

        <div className="metric-card metric-investment">
          <div className="metric-icon">💸</div>
          <div className="metric-content">
            <p className="metric-label">Total Investment</p>
            <h2 className="metric-value">KES {totalInvestment.toLocaleString()}</h2>
            <p className="metric-detail">Across all cycles</p>
          </div>
        </div>

        <div className="metric-card metric-revenue">
          <div className="metric-icon">💵</div>
          <div className="metric-content">
            <p className="metric-label">Total Revenue</p>
            <h2 className="metric-value">KES {totalRevenue.toLocaleString()}</h2>
            <p className="metric-detail">All sales</p>
          </div>
        </div>

        <div className="metric-card metric-profit">
          <div className="metric-icon">📈</div>
          <div className="metric-content">
            <p className="metric-label">Net Profit</p>
            <h2 className="metric-value">KES {netProfit.toLocaleString()}</h2>
            <p className="metric-detail">{profitMargin}% margin</p>
          </div>
        </div>
      </div>

      {/* Charts Section */}
      <div className="charts-section">
        <div className="chart-container">
          <h3>💰 Cost vs Revenue by Cycle</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={costRevenueData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e0e0e0" />
              <XAxis dataKey="name" stroke="#666" />
              <YAxis stroke="#666" />
              <Tooltip 
                contentStyle={{ backgroundColor: '#f3efea', border: '2px solid #0E4C36', borderRadius: '8px' }}
                cursor={{ fill: 'rgba(94, 187, 94, 0.1)' }}
              />
              <Legend />
              <Bar dataKey="Cost" fill="#8B6F47" radius={[8, 8, 0, 0]} />
              <Bar dataKey="Revenue" fill="#5EBB5E" radius={[8, 8, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-container">
          <h3>📊 Profitability Trend</h3>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={profitTrendData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e0e0e0" />
              <XAxis dataKey="name" stroke="#666" />
              <YAxis stroke="#666" />
              <Tooltip contentStyle={{ backgroundColor: '#f3efea', border: '2px solid #0E4C36', borderRadius: '8px' }} />
              <Legend />
              <Line type="monotone" dataKey="Profit" stroke="#5EBB5E" strokeWidth={3} dot={{ fill: '#0E4C36', r: 6 }} />
              <Line type="monotone" dataKey="cumulative" stroke="#F3A500" strokeWidth={2} strokeDasharray="5 5" />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-container">
          <h3>🎯 Cycle Status Distribution</h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={statusData}
                cx="40%"
                cy="50%"
                innerRadius={50}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
                label={false}
              >
                {statusData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.color} />
                ))}
              </Pie>
              <Tooltip formatter={(value) => `${value} cycle(s)`} />
              <Legend 
                verticalAlign="middle" 
                align="right"
                layout="vertical"
                formatter={(value, entry) => `${entry.payload.name}: ${entry.payload.value}`}
              />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Performance Gauge */}
      <div className="performance-section">
        <div className="gauge-container">
          <h3>📈 Yield Performance</h3>
          <div className="gauge">
            <div className="gauge-fill" style={{ width: `${Math.min(Math.max(avgYieldImprovement + 100, 0), 100)}%` }}></div>
            <span className="gauge-label">{avgYieldImprovement}% above target</span>
          </div>
        </div>

        <div className="recent-activity">
          <h3>⏱️ Recent Activity</h3>
          <div className="activity-list">
            {recentActivity.map((item, idx) => (
              <div key={idx} className="activity-item">
                <span className="activity-icon">{item.icon}</span>
                <div className="activity-details">
                  <p className="activity-action">{item.action}</p>
                  <p className="activity-cycle">{item.cycle}</p>
                </div>
                <span className="activity-time">{item.time}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
