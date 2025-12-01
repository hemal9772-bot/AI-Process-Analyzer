"""
AI-Powered OS Process Performance Analyzer - Backend
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import psutil
import time
from datetime import datetime
from collections import defaultdict
import anthropic
import os
import json

app = Flask(__name__)
CORS(app)

# Store process history
process_history = defaultdict(list)
MAX_HISTORY = 20

def get_process_info():
    """Collect real-time process information"""
    processes = []
    
    try:
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_info', 'num_threads', 'create_time']):
            try:
                info = proc.info
                pid = info['pid']
                
                create_time = info['create_time']
                uptime = time.time() - create_time
                memory_mb = info['memory_info'].rss / (1024 * 1024) if info['memory_info'] else 0
                cpu_percent = info['cpu_percent'] or 0
                
                process_data = {
                    'pid': pid,
                    'name': info['name'],
                    'cpu': round(cpu_percent, 2),
                    'memory': round(memory_mb, 2),
                    'threads': info['num_threads'] or 1,
                    'uptime': int(uptime),
                    'history': process_history[pid][-10:] if pid in process_history else []
                }
                
                process_history[pid].append(cpu_percent)
                if len(process_history[pid]) > MAX_HISTORY:
                    process_history[pid].pop(0)
                
                processes.append(process_data)
                
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                continue
                
    except Exception as e:
        print(f"Error collecting process info: {e}")
    
    processes.sort(key=lambda x: x['cpu'], reverse=True)
    return processes[:50]

def get_system_stats():
    """Get overall system statistics"""
    try:
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        return {
            'cpu': {
                'percent': cpu_percent,
                'count': psutil.cpu_count(),
                'freq': psutil.cpu_freq().current if psutil.cpu_freq() else 0
            },
            'memory': {
                'total': memory.total / (1024**3),
                'available': memory.available / (1024**3),
                'percent': memory.percent,
                'used': memory.used / (1024**3)
            },
            'disk': {
                'total': disk.total / (1024**3),
                'used': disk.used / (1024**3),
                'free': disk.free / (1024**3),
                'percent': disk.percent
            },
            'timestamp': datetime.now().isoformat()
        }
    except Exception as e:
        print(f"Error getting system stats: {e}")
        return {}

@app.route('/api/processes', methods=['GET'])
def get_processes():
    """Endpoint to get current process list"""
    try:
        processes = get_process_info()
        system_stats = get_system_stats()
        
        return jsonify({
            'processes': processes,
            'system': system_stats,
            'success': True
        })
    except Exception as e:
        return jsonify({
            'error': str(e),
            'success': False
        }), 500

@app.route('/api/analyze', methods=['POST'])
def analyze_processes():
    """Endpoint to perform AI analysis"""
    try:
        data = request.json
        processes = data.get('processes', [])
        
        if not processes:
            return jsonify({'error': 'No process data provided'}), 400
        
        # Prepare analysis data
        total_processes = len(processes)
        avg_cpu = sum(p['cpu'] for p in processes) / total_processes
        avg_memory = sum(p['memory'] for p in processes) / total_processes
        
        top_cpu = sorted(processes, key=lambda x: x['cpu'], reverse=True)[:5]
        top_memory = sorted(processes, key=lambda x: x['memory'], reverse=True)[:5]
        
        # Simple rule-based analysis (fallback)
        bottlenecks = []
        optimizations = []
        
        for proc in top_cpu[:3]:
            if proc['cpu'] > 70:
                bottlenecks.append({
                    'process': proc['name'],
                    'pid': proc['pid'],
                    'severity': 'Critical',
                    'issue': f'Very high CPU usage: {proc["cpu"]:.1f}%'
                })
                optimizations.append({
                    'process': proc['name'],
                    'recommendation': 'Consider limiting process priority or reviewing efficiency'
                })
            elif proc['cpu'] > 40:
                bottlenecks.append({
                    'process': proc['name'],
                    'pid': proc['pid'],
                    'severity': 'Warning',
                    'issue': f'Elevated CPU usage: {proc["cpu"]:.1f}%'
                })
        
        health = 'Good' if avg_cpu < 50 else 'Fair' if avg_cpu < 75 else 'Poor'
        
        analysis_result = {
            'bottlenecks': bottlenecks if bottlenecks else [{'process': 'System', 'pid': 0, 'severity': 'Info', 'issue': 'No bottlenecks detected'}],
            'optimizations': optimizations if optimizations else [{'process': 'System', 'recommendation': 'System running optimally'}],
            'systemHealth': f'System health is {health}. Average CPU: {avg_cpu:.1f}%, Memory: {avg_memory:.0f}MB',
            'predictedIssues': ['Monitor high CPU processes'] if avg_cpu > 60 else ['System stable']
        }
        
        return jsonify({
            'analysis': analysis_result,
            'success': True
        })
        
    except Exception as e:
        print(f"Analysis error: {e}")
        return jsonify({
            'error': str(e),
            'success': False
        }), 500

@app.route('/api/forecast', methods=['POST'])
def forecast_resources():
    """Endpoint to forecast resources"""
    try:
        data = request.json
        processes = data.get('processes', [])
        
        trends = []
        for proc in processes[:10]:
            if proc.get('history'):
                recent_avg = sum(proc['history'][-5:]) / min(5, len(proc['history']))
                trends.append({
                    'name': proc['name'],
                    'trend': 'increasing' if proc['cpu'] > recent_avg else 'stable'
                })
        
        increasing = sum(1 for t in trends if t['trend'] == 'increasing')
        
        forecast_result = {
            'cpuForecast': f'{increasing} of {len(trends)} top processes show increasing CPU trends. System load may rise.',
            'memoryForecast': 'Memory usage appears stable based on current data.',
            'recommendations': [
                'Monitor processes with increasing CPU usage',
                'Consider optimization for high-resource processes',
                'Review background services if CPU > 80%'
            ],
            'confidence': 'Medium',
            'riskLevel': 'High' if increasing > 5 else 'Medium' if increasing > 2 else 'Low'
        }
        
        return jsonify({
            'forecast': forecast_result,
            'success': True
        })
        
    except Exception as e:
        print(f"Forecast error: {e}")
        return jsonify({
            'error': str(e),
            'success': False
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("🚀 Starting AI Process Analyzer Backend...")
    print("📡 Server running on http://localhost:5000")
    print("💡 Access API at: http://localhost:5000/api/processes")
    app.run(debug=True, host='0.0.0.0', port=5000)