// API基础URL
const API_BASE = '';

// DOM元素
const habitForm = document.getElementById('habit-form');
const habitsList = document.getElementById('habits-list');
const recordModal = document.getElementById('record-modal');
const recordForm = document.getElementById('record-form');
const analysisModal = document.getElementById('analysis-modal');
const analysisContent = document.getElementById('analysis-content');
const closeModalButtons = document.querySelectorAll('.close');

// 关闭模态框
closeModalButtons.forEach(button => {
    button.addEventListener('click', () => {
        recordModal.style.display = 'none';
        analysisModal.style.display = 'none';
    });
});

// 点击模态框外部关闭
window.addEventListener('click', (event) => {
    if (event.target === recordModal) {
        recordModal.style.display = 'none';
    }
    if (event.target === analysisModal) {
        analysisModal.style.display = 'none';
    }
});

// 添加新习惯
habitForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const name = document.getElementById('habit-name').value;
    const description = document.getElementById('habit-description').value;
    
    try {
        const response = await fetch(`${API_BASE}/habits/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ name, description }),
        });
        
        if (response.ok) {
            const habit = await response.json();
            alert('习惯添加成功！');
            habitForm.reset();
            loadHabits();
        } else {
            const error = await response.json();
            alert('添加失败：' + (error.detail || '未知错误'));
        }
    } catch (error) {
        console.error('Error:', error);
        alert('网络错误：' + error.message);
    }
});

// 打卡记录表单提交
recordForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const habitId = document.getElementById('record-habit-id').value;
    const completed = document.getElementById('record-completed').checked;
    const note = document.getElementById('record-note').value;
    
    try {
        const response = await fetch(`${API_BASE}/records/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ habit_id: parseInt(habitId), completed, note }),
        });
        
        if (response.ok) {
            const record = await response.json();
            alert('打卡记录提交成功！');
            recordModal.style.display = 'none';
            recordForm.reset();
            loadHabits(); // 重新加载习惯列表以更新记录
        } else {
            const error = await response.json();
            alert('提交失败：' + (error.detail || '未知错误'));
        }
    } catch (error) {
        console.error('Error:', error);
        alert('网络错误：' + error.message);
    }
});

// 加载所有习惯
async function loadHabits() {
    try {
        const response = await fetch(`${API_BASE}/habits/`);
        if (response.ok) {
            const habits = await response.json();
            renderHabits(habits);
        } else {
            console.error('Failed to load habits');
        }
    } catch (error) {
        console.error('Error loading habits:', error);
    }
}

// 渲染习惯列表
function renderHabits(habits) {
    habitsList.innerHTML = '';
    
    if (habits.length === 0) {
        habitsList.innerHTML = '<p>暂无习惯，请添加一个新习惯。</p>';
        return;
    }
    
    habits.forEach(habit => {
        const habitElement = document.createElement('div');
        habitElement.className = 'habit-card';
        habitElement.innerHTML = `
            <h3>${habit.name}</h3>
            <p>${habit.description || '无描述'}</p>
            <div class="habit-actions">
                <button class="btn btn-success" onclick="openRecordModal(${habit.id})">打卡</button>
                <button class="btn btn-info" onclick="viewRecords(${habit.id})">查看记录</button>
                <button class="btn btn-warning" onclick="analyzeHabit(${habit.id})">分析</button>
                <button class="btn btn-danger btn-small" onclick="deleteHabit(${habit.id})">删除</button>
            </div>
        `;
        habitsList.appendChild(habitElement);
    });
}

// 打开打卡模态框
function openRecordModal(habitId) {
    document.getElementById('record-habit-id').value = habitId;
    document.getElementById('record-completed').checked = false;
    document.getElementById('record-note').value = '';
    recordModal.style.display = 'block';
}

// 查看记录
async function viewRecords(habitId) {
    try {
        // 获取习惯记录
        const response = await fetch(`${API_BASE}/habits/${habitId}/records`);
        if (response.ok) {
            const records = await response.json();
            
            // 显示记录在分析模态框中
            let content = `<h3>习惯记录</h3>`;
            
            if (records.length === 0) {
                content += '<p>暂无打卡记录。</p>';
            } else {
                records.forEach(record => {
                    const date = new Date(record.created_at).toLocaleString();
                    const status = record.completed ? 
                        '<span class="record-completed">已完成</span>' : 
                        '<span class="record-not-completed">未完成</span>';
                    
                    content += `
                        <div class="record-item ${record.completed ? 'completed' : ''}">
                            <div class="record-date">${date}</div>
                            <div>状态: ${status}</div>
                            ${record.note ? `<div class="record-note">备注: ${record.note}</div>` : ''}
                        </div>
                    `;
                });
            }
            
            analysisContent.innerHTML = content;
            analysisModal.style.display = 'block';
        }
    } catch (error) {
        console.error('Error viewing records:', error);
        alert('查看记录失败：' + error.message);
    }
}

// 分析习惯
async function analyzeHabit(habitId) {
    try {
        const response = await fetch(`${API_BASE}/habits/${habitId}/analysis`);
        if (response.ok) {
            const analysis = await response.json();
            
            const content = `
                <h3>分析结果</h3>
                <div><strong>分析：</strong></div>
                <div>${analysis.analysis.replace(/\n/g, '<br>')}</div>
                <div><strong>建议：</strong></div>
                <div>${analysis.recommendations.replace(/\n/g, '<br>')}</div>
            `;
            
            analysisContent.innerHTML = content;
            analysisModal.style.display = 'block';
        } else {
            const error = await response.json();
            alert('分析失败：' + (error.detail || '未知错误'));
        }
    } catch (error) {
        console.error('Error analyzing habit:', error);
        alert('分析失败：' + error.message);
    }
}

// 删除习惯
async function deleteHabit(habitId) {
    if (!confirm('确定要删除这个习惯吗？')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/habits/${habitId}`, {
            method: 'DELETE',
        });
        
        if (response.ok) {
            alert('习惯删除成功！');
            loadHabits();
        } else {
            const error = await response.json();
            alert('删除失败：' + (error.detail || '未知错误'));
        }
    } catch (error) {
        console.error('Error deleting habit:', error);
        alert('删除失败：' + error.message);
    }
}

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', () => {
    loadHabits();
});
