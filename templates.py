#!/usr/bin/env python3
# Templates File - Event Management System
# ملف القوالب - نظام إدارة الفعاليات

LOGIN_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>تسجيل الدخول - نظام إدارة الفعاليات</title>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        /* Soft gradient shimmer on body */
        @keyframes bgShift{
        0%{ background-position: 0% 50%; }
        50%{ background-position: 100% 50%; }
        100%{ background-position: 0% 50%; }
        }
        body{
        background: linear-gradient(135deg, var(--primary-500), var(--primary-700));
        background-size: 200% 200%;
        animation: bgShift 18s ease infinite;
        }

        /* Hover lift for cards/buttons */
        .stat-card, .event-card, .user-btn{
        transition: transform .25s ease, box-shadow .25s ease, border-color .25s ease;
        }
        .stat-card:hover, .event-card:hover, .user-btn:hover{
        transform: translateY(-4px);
        box-shadow: 0 14px 36px rgba(0,0,0,.16);
        }

        /* Respect reduced motion */
        @media (prefers-reduced-motion: reduce){
        body{ animation: none; }
        .stat-card, .event-card, .user-btn{ transition: none; }
        }

        :root{
        /* Primary theme (Crimson) */
        --primary-700:#6D122E;
        --primary-600:#7A1534;
        --primary-500:#8A1739; /* requested */
        --primary-400:#A11D46;
        --primary-300:#BF3A61;
        --primary-200:#E4A4B7;
        --primary-100:#F6E7EC;

        /* Neutrals */
        --ink-900:#1F2937;
        --ink-700:#374151;
        --ink-600:#4B5563;
        --ink-500:#6B7280;
        --surface:white;
        --frost:rgba(255,255,255,.95);

        /* Utility */
        --ring: rgba(138,23,57,.18);  /* focus glow */
        --shadow: 0 8px 32px rgba(0,0,0,.12);
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Cairo', sans-serif;
            background: linear-gradient(135deg, var(--primary-500) 0%, var(--primary-700) 100%);
            min-height: 100vh; direction: rtl;
            display: flex; align-items: center; justify-content: center;
        }
        .login-container {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px); border-radius: 20px;
            padding: 3rem; box-shadow: 0 8px 32px rgba(0,0,0,0.1);
            width: 100%; max-width: 450px;
        }
        .login-header { text-align: center; margin-bottom: 2.5rem; }
        .login-title {
            font-size: 2.5rem; font-weight: 700; color: #2d3748; margin-bottom: 0.5rem;
        }
        .login-subtitle { color: #4a5568; font-size: 1.1rem; }
        .form-group { margin-bottom: 1.5rem; }
        .form-label {
            display: block; font-weight: 600; color: #2d3748;
            margin-bottom: 0.5rem; font-size: 1rem;
        }
        .form-input {
            width: 100%; padding: 1rem; border: 2px solid #e2e8f0;
            border-radius: 12px; font-family: 'Cairo', sans-serif;
            font-size: 1rem; transition: all 0.3s ease;
            background: rgba(255, 255, 255, 0.9);
        }
        .form-input:focus {
            outline: none; border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        .login-btn {
            background: linear-gradient(135deg, var(--primary-500) 0%, var(--primary-700) 100%);
            color: white; border: none; padding: 1rem 2rem;
            border-radius: 12px; font-family: 'Cairo', sans-serif;
            font-size: 1.1rem; font-weight: 600; cursor: pointer;
            transition: all 0.3s ease; width: 100%;
        }
        .login-btn:hover { box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3); }

        .flash {
            padding: 1rem 1.5rem; border-radius: 12px;
            margin-bottom: 2rem; font-weight: 600;
        }
        .flash.success { background: #c6f6d5; color: #2f855a; border: 2px solid #9ae6b4; }
        .flash.error { background: #fed7d7; color: #c53030; border: 2px solid #feb2b2; }
        .default-users {
            background: #e2e8f0; border-radius: 10px;
            padding: 1.5rem; margin-top: 2rem;
            font-size: 0.9rem; color: #4a5568;
        }
        .default-users h4 { color: #2d3748; margin-bottom: 1rem; }
        .user-item { margin-bottom: 0.5rem; }
    </style>
</head>
<body>
    <div class="login-container">
        <div class="login-header">
            <h1 class="login-title">🎓</h1>
            <h2 class="login-title">نظام إدارة الفعاليات</h2>
            <p class="login-subtitle">قسم الفعاليات والبرامج الجامعية</p>
        </div>
        
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, msg in messages %}
                    <div class="flash {{ category }}">{{ msg }}</div>
                {% endfor %}
            {% endif %}
        {% endwith %}
        
        <form method="post">
            <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
            <div class="form-group">
                <label class="form-label" for="username">اسم المستخدم</label>
                <input class="form-input" id="username" name="username" required>
            </div>
            
            <div class="form-group">
                <label class="form-label" for="password">كلمة المرور</label>
                <input class="form-input" id="password" name="password" type="password" required>
            </div>
            
            <button type="submit" class="login-btn">تسجيل الدخول</button>
        </form>
        
        <div class="default-users">
            <h4>المستخدمين الافتراضيين:</h4>
            <div class="user-item"><strong>مدير:</strong> admin / admin123</div>
            <div class="user-item"><strong>منسق:</strong> coordinator / coord123</div>
            <div class="user-item"><strong>مشاهد:</strong> viewer / view123</div>
        </div>
    </div>
</body>
</html>
"""

INDEX_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>نظام إدارة الفعاليات</title>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        /* ——— Fix clipped date boxes ——— */
        .date-section{
        /* was: overflow: hidden;  */
        overflow: visible;          /* let the box (and its contents) render fully */
        }

        /* ——— Ensure the form column stays on top of hovered cards ——— */
        .form-section{ position: relative; z-index: 2; }
        .events-section{ position: relative; z-index: 1; }
        .form-select{
        appearance:none; -webkit-appearance:none;
        padding-inline-end: 2.25rem;
        background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 20 20' fill='%238A1739'><path d='M5.5 7.5l4.5 4.5 4.5-4.5'/></svg>");
        background-repeat:no-repeat;
        background-position: left .75rem center; /* arrow on left (RTL) */
        background-size: 1rem;
        }
        html[dir="ltr"] .form-select{ background-position: right .75rem center; }


            /* Soft gradient shimmer on body */
        @keyframes bgShift{
        0%{ background-position: 0% 50%; }
        50%{ background-position: 100% 50%; }
        100%{ background-position: 0% 50%; }
        }
        body{
        background: linear-gradient(135deg, var(--primary-500), var(--primary-700));
        background-size: 200% 200%;
        animation: bgShift 18s ease infinite;
        }

        /* Hover lift for cards/buttons */
        .stat-card, .event-card, .user-btn{
        transition: transform .25s ease, box-shadow .25s ease, border-color .25s ease;
        }
        .stat-card:hover, .event-card:hover, .user-btn:hover{
        transform: translateY(-4px);
        box-shadow: 0 14px 36px rgba(0,0,0,.16);
        }

        /* Respect reduced motion */
        @media (prefers-reduced-motion: reduce){
        body{ animation: none; }
        .stat-card, .event-card, .user-btn{ transition: none; }
        }

        :root{
        /* Primary theme (Crimson) */
        --primary-700:#6D122E;
        --primary-600:#7A1534;
        --primary-500:#8A1739; /* requested */
        --primary-400:#A11D46;
        --primary-300:#BF3A61;
        --primary-200:#E4A4B7;
        --primary-100:#F6E7EC;

        /* Neutrals */
        --ink-900:#1F2937;
        --ink-700:#374151;
        --ink-600:#4B5563;
        --ink-500:#6B7280;
        --surface:white;
        --frost:rgba(255,255,255,.95);

        /* Utility */
        --ring: rgba(138,23,57,.18);  /* focus glow */
        --shadow: 0 8px 32px rgba(0,0,0,.12);
        }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Cairo', sans-serif;
            background: linear-gradient(135deg, var(--primary-500) 0%, var(--primary-700) 100%);
            min-height: 100vh; direction: rtl;
        }
        .header {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px); padding: 2rem 0;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        }
        .container { max-width: 1400px; margin: 0 auto; padding: 0 2rem; }
        .header-content { display: flex; justify-content: space-between; align-items: center; }
        .main-title {
            font-size: 2.5rem; font-weight: 700; color: #2d3748;
            margin-bottom: 0.5rem; text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }
        .subtitle { font-size: 1.2rem; color: #4a5568; font-weight: 400; }
        .view-toggle {
            display: flex; gap: 0.5rem; background: #f7fafc;
            border-radius: 12px; padding: 0.5rem;
        }
        .view-btn {
            padding: 0.75rem 1.5rem; border: none; border-radius: 8px;
            font-family: 'Cairo', sans-serif; font-weight: 600;
            text-decoration: none; transition: all 0.3s ease; cursor: pointer;
        }
        .view-btn.active{
            background: var(--primary-500); color:#fff;
            box-shadow: 0 4px 12px rgba(138,23,57,.28);
        }

        .view-btn:not(.active) { background: transparent; color: #4a5568; }
        .user-info {
            background: #f7fafc; border-radius: 12px;
            padding: 1rem; text-align: center; min-width: 200px;
        }
        .user-name { font-weight: 700; color: #2d3748; margin-bottom: 0.5rem; }
        .user-role { font-size: 0.9rem; color: #4a5568; margin-bottom: 1rem; }
        .user-actions { display: flex; gap: 0.5rem; justify-content: center; flex-wrap: wrap; }
        .user-btn {
            padding: 0.5rem 1rem; border: none; border-radius: 8px;
            font-family: 'Cairo', sans-serif; font-size: 0.9rem;
            font-weight: 600; text-decoration: none; cursor: pointer;
            transition: all 0.3s ease;
        }
        .manage-btn { background: #48bb78; color: white; }
        .logout-btn { background: #e53e3e; color: white; }
        .user-btn:hover { transform: translateY(-2px); text-decoration: none; color: white; }
        .dashboard { padding: 3rem 0; }
        .stats-grid {
            display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1.5rem; margin-bottom: 3rem;
        }
        .stat-card {
            background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(10px);
            border-radius: 20px; padding: 2rem; text-align: center;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        .stat-card:hover { transform: translateY(-5px); box-shadow: 0 12px 40px rgba(0,0,0,0.15); }
        .stat-number { font-size: 2.5rem; font-weight: 700; color: var(--primary-500); margin-bottom: 0.5rem; }

        .stat-label { font-size: 1rem; color: #4a5568; font-weight: 600; }
        .main-content {
            display: grid; grid-template-columns: 400px 1fr;
            gap: 3rem; align-items: start;
        }
        @media (max-width: 1200px) {
            .main-content { grid-template-columns: 1fr; gap: 2rem; }
        }
        .form-section, .events-section {
            background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(10px);
            border-radius: 20px; padding: 2.5rem;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        }
        .form-section { height: fit-content; }
        .section-title {
            font-size: 1.8rem; font-weight: 700; color: #2d3748;
            margin-bottom: 2rem; text-align: center;
        }
        .form-group { margin-bottom: 1.5rem; }
        .form-label {
            display: block; font-weight: 600; color: #2d3748;
            margin-bottom: 0.5rem; font-size: 1rem;
        }
        .form-input, .form-select, .form-textarea {
            width: 100%; padding: 1rem; border: 2px solid #e2e8f0;
            border-radius: 12px; font-family: 'Cairo', sans-serif;
            font-size: 1rem; transition: all 0.3s ease;
            background: rgba(255, 255, 255, 0.9);
        }
        
        /* === Date & Time inputs in RTL (no spill) === */
        .form-input[type="date"],
        .form-input[type="time"]{
        direction: ltr;                 /* numbers flow naturally */
        text-align: left;
        appearance: none;
        -webkit-appearance: none;
        position: relative;
        width: 100%;
        padding-inline-start: 0.875rem;
        padding-inline-end: 2.25rem;    /* reserve space for the icon */
        background-color: #fff;
        background-clip: padding-box;   /* keep background inside the rounded border */
        }

        /* place the native calendar icon on the logical end (right in RTL) */
        .form-input[type="date"]::-webkit-calendar-picker-indicator,
        .form-input[type="time"]::-webkit-calendar-picker-indicator{
        position: absolute;
        inset-inline-end: .6rem;        /* right in RTL, left in LTR */
        inset-block: 0;
        margin: auto 0;
        opacity: .75;
        cursor: pointer;
        }

        /* normalize inner field rendering (Chrome/WebKit quirk) */
        .form-input[type="date"]::-webkit-datetime-edit,
        .form-input[type="time"]::-webkit-datetime-edit{
        text-align: left;
        padding: 0;
        }

        /* smaller focus ring so it doesn't hit the card edge */
        .form-input[type="date"]:focus,
        .form-input[type="time"]:focus{
        border-color: var(--primary-500);
        box-shadow: 0 0 0 2px var(--ring);
        }

        
        .form-input:focus, .form-select:focus, .form-textarea:focus {
            outline: none; border-color: var(--primary-500);
            box-shadow: 0 0 0 3px var(--ring);
        }

        .form-textarea { min-height: 100px; resize: vertical; }
        .btn {
            background: linear-gradient(135deg, var(--primary-500) 0%, var(--primary-700) 100%);
            color: white; border: none; padding: 1rem 2rem;
            border-radius: 12px; font-family: 'Cairo', sans-serif;
            font-size: 1.1rem; font-weight: 600; cursor: pointer;
            transition: all 0.3s ease; width: 100%;
        }
        .login-btn:hover, .btn:hover{ box-shadow: 0 8px 25px rgba(138,23,57,.30); }

        
        /* Grid layouts for form sections */
        .type-group, .time-group, .date-group {
            display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;
        }
        
        .date-section {
            background: #f8f9ff; border: 2px solid #e2e8f0;
            border-radius: 12px; padding: 1.5rem; margin-bottom: 1.5rem;
        }
        .date-section-title {
            font-size: 1.1rem; font-weight: 600; color: #2d3748;
            margin-bottom: 1rem; text-align: center;
        }
        
        /* Task management styles */
        .task-input-group {
            display: grid; grid-template-columns: 2fr 1fr auto;
            gap: 0.5rem; margin-bottom: 0.5rem; align-items: center;
        }
        .add-task-btn {
            background: #48bb78; color: white; border: none;
            padding: 0.5rem 1rem; border-radius: 8px; cursor: pointer;
            font-family: 'Cairo', sans-serif; margin-bottom: 1rem;
        }
        .remove-task-btn {
            background: #e53e3e; color: white; border: none;
            padding: 0.5rem; border-radius: 6px;
            cursor: pointer; font-size: 0.8rem;
        }
        
        /* Event display styles */
        .events-grid { display: grid; gap: 1.5rem; }
        .event-card {
            background: linear-gradient(135deg, #f7fafc 0%, #edf2f7 100%);
            border: 2px solid #e2e8f0; border-radius: 16px;
            padding: 1.5rem; transition: all 0.3s ease;
            position: relative; overflow: hidden;
        }
        .event-card::before {
            content: ''; position: absolute; top: 0; right: 0;
            width: 6px; height: 100%; background: var(--event-color, #667eea);
        }
        .event-card:hover {
            border-color: #667eea; transform: translateY(-3px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        }
        .event-header {
            display: flex; justify-content: space-between;
            align-items: flex-start; margin-bottom: 1rem;
        }
        .event-title { font-size: 1.3rem; font-weight: 700; color: #2d3748; flex: 1; }
        .event-badges { display: flex; flex-direction: column; gap: 0.5rem; align-items: flex-end; }
        .event-status, .event-type, .dept-type {
            padding: 0.3rem 0.8rem; border-radius: 15px;
            font-size: 0.8rem; font-weight: 600;
            text-align: center; min-width: 80px;
        }
        .status-not_started { background: #fed7d7; color: #c53030; }
        .status-preparation { background: #fef5e7; color: #d69e2e; }
        .status-in_progress { background: #bee3f8; color: #2b6cb0; }
        .status-completed { background: #c6f6d5; color: #2f855a; }
        .status-postponed { background: #e2e8f0; color: #4a5568; }
        .status-cancelled { background: #feb2b2; color: #e53e3e; }
        .dept-internal { background: #c6f6d5; color: #2f855a; }
        .dept-external { background: #fed7d7; color: #c53030; }
        .event-details {
            display: grid; grid-template-columns: 1fr 1fr;
            gap: 1rem; margin-bottom: 1rem;
            font-size: 0.95rem; color: #4a5568;
        }
        .event-meta { display: flex; justify-content: space-between; align-items: center; }
        .file-stats { display: flex; gap: 1rem; font-size: 0.85rem; color: #718096; }
        .event-link{ background: var(--primary-500); color:#fff; padding: .5rem 1.5rem; border-radius: 8px; text-decoration:none; font-weight:600; transition: all .3s ease; }
        .event-link:hover{ background: var(--primary-600); transform: translateY(-2px); color:#fff; text-decoration:none; }

        .flash {
            padding: 1rem 1.5rem; border-radius: 12px;
            margin-bottom: 2rem; font-weight: 600;
        }
        .flash.success { background: #c6f6d5; color: #2f855a; border: 2px solid #9ae6b4; }
        .flash.error { background: #fed7d7; color: #c53030; border: 2px solid #feb2b2; }
        .permission-notice {
            background: #fef5e7; color: #d69e2e; padding: 1rem;
            border-radius: 8px; margin-bottom: 2rem;
            text-align: center; font-weight: 600;
        }
        
        /* Responsive design */
        @media (max-width: 768px) {
            .date-group, .time-group, .type-group {
                grid-template-columns: 1fr;
            }
            .task-input-group {
                grid-template-columns: 1fr;
                gap: 0.5rem;
            }
        }
        /* === Widen the right form panel (فورم) and keep layout responsive === */

        /* container a bit wider to make room */
        .container { max-width: 1600px; }

        /* increase right-panel width (was a fixed 400px) */
        .main-content{
        display: grid;
        grid-template-columns: clamp(520px, 34vw, 640px) 1fr; /* right panel, left list */
        gap: 3rem;
        align-items: start;
        }

        /* keep the “date boxes clipped” fix from earlier */
        .date-section{ overflow: visible; }

        /* make sure form stays above hovering cards */
        .form-section{ position: relative; z-index: 2; }
        .events-section{ position: relative; z-index: 1; }
        .event-card{ position: relative; z-index: 0; }
        .event-card:hover{ z-index: 0; }

        /* optional: tighten padding a bit on small screens */
        @media (max-width: 1400px){
        .form-section{ padding: 2rem; }
        }

    </style>
</head>
<body>
    <div class="header">
        <div class="container">
            <div class="header-content">
                <div class="view-toggle">
                    <a href="?view=list" class="view-btn active">📋 قائمة الفعاليات</a>
                    <a href="?view=calendar" class="view-btn">📅 التقويم</a>
                </div>
                <div style="text-align: center; flex: 1;">
                    <h1 class="main-title">نظام إدارة الفعاليات</h1>
                    <p class="subtitle">قسم الفعاليات والبرامج الجامعية 2025</p>
                </div>
                <div class="user-info">
                    <div class="user-name">{{ g.user.full_name }}</div>
                    <div class="user-role">{{ user_roles.get(g.user.role, {}).get('name', g.user.role) }}</div>
                    <div class="user-actions">
                        {% if has_permission('manage_users') %}
                        <a href="{{ url_for('manage_users') }}" class="user-btn manage-btn">إدارة المستخدمين</a>
                        {% endif %}
                        <a href="{{ url_for('logout') }}" class="user-btn logout-btn">تسجيل الخروج</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <div class="dashboard">
        <div class="container">
            {% with messages = get_flashed_messages(with_categories=true) %}
                {% if messages %}
                    {% for category, msg in messages %}
                        <div class="flash {{ category }}">{{ msg }}</div>
                    {% endfor %}
                {% endif %}
            {% endwith %}
            
            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-number">{{ total_events }}</div>
                    <div class="stat-label">إجمالي الفعاليات</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{{ status_counts.get('completed', 0) }}</div>
                    <div class="stat-label">فعاليات مكتملة</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{{ status_counts.get('in_progress', 0) }}</div>
                    <div class="stat-label">قيد التنفيذ</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{{ status_counts.get('preparation', 0) }}</div>
                    <div class="stat-label">قيد التحضير</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{{ dept_counts.get('internal', 0) }}</div>
                    <div class="stat-label">فعاليات القسم</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{{ dept_counts.get('external', 0) }}</div>
                    <div class="stat-label">فعاليات خارجية</div>
                </div>
            </div>
            
            <div class="main-content">
                {% if has_permission('create') %}
                <div class="form-section">
                    <h2 class="section-title">إضافة فعالية جديدة</h2>
                    <form method="post" action="{{ url_for('create_event') }}" enctype="multipart/form-data" id="eventForm">
                        <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
                        <div class="form-group">
                            <label class="form-label" for="name">اسم الفعالية *</label>
                            <input class="form-input" id="name" name="name" required>
                        </div>
                        
                        <div class="type-group">
                            <div class="form-group">
                                <label class="form-label" for="event_type">نوع الفعالية</label>
                                <select class="form-select" id="event_type" name="event_type">
                                    {% for key, value in event_types.items() %}
                                        <option value="{{ key }}">{{ value.name }}</option>
                                    {% endfor %}
                                </select>
                            </div>
                            
                            <div class="form-group">
                                <label class="form-label" for="dept_type">الجهة المسؤولة</label>
                                <select class="form-select" id="dept_type" name="dept_type">
                                    {% for key, value in dept_types.items() %}
                                        <option value="{{ key }}">{{ value.name }}</option>
                                    {% endfor %}
                                </select>
                            </div>
                        </div>
                        
                        <!-- Preparation Period -->
                        <div class="date-section">
                            <div class="date-section-title">🛠️ فترة التحضير</div>
                            <div class="date-group">
                                <div class="form-group">
                                    <label class="form-label" for="preparation_start_date">تاريخ بداية التحضير</label>
                                    <input class="form-input" id="preparation_start_date" name="preparation_start_date" type="date">
                                </div>
                                <div class="form-group">
                                    <label class="form-label" for="preparation_end_date">تاريخ انتهاء التحضير</label>
                                    <input class="form-input" id="preparation_end_date" name="preparation_end_date" type="date">
                                </div>
                            </div>
                        </div>
                        
                        <!-- Event Period -->
                        <div class="date-section">
                            <div class="date-section-title">🎯 فترة الفعالية</div>
                            <div class="date-group">
                                <div class="form-group">
                                    <label class="form-label" for="event_start_date">تاريخ بداية الفعالية</label>
                                    <input class="form-input" id="event_start_date" name="event_start_date" type="date">
                                </div>
                                <div class="form-group">
                                    <label class="form-label" for="event_end_date">تاريخ انتهاء الفعالية</label>
                                    <input class="form-input" id="event_end_date" name="event_end_date" type="date">
                                </div>
                            </div>
                            
                            <div class="time-group">
                                <div class="form-group">
                                    <label class="form-label" for="start_time">وقت البداية</label>
                                    <input class="form-input" id="start_time" name="start_time" type="time">
                                </div>
                                <div class="form-group">
                                    <label class="form-label" for="end_time">وقت النهاية</label>
                                    <input class="form-input" id="end_time" name="end_time" type="time">
                                </div>
                            </div>
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="location">مكان الفعالية</label>
                            <input class="form-input" id="location" name="location">
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="organizing_body">الجهة المنظمة</label>
                            <input class="form-input" id="organizing_body" name="organizing_body">
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="supervisor">المشرف</label>
                            <input class="form-input" id="supervisor" name="supervisor">
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="description">وصف مختصر للفعالية</label>
                            <textarea class="form-textarea" id="description" name="description"></textarea>
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label">المهام والمسؤوليات</label>
                            <div id="tasks-container">
                                <div class="task-input-group">
                                    <input class="form-input" name="task_name" placeholder="اسم المهمة" style="padding: 0.8rem; font-size: 0.9rem;">
                                    <input class="form-input" name="task_assignee" placeholder="المسؤول" style="padding: 0.8rem; font-size: 0.9rem;">
                                    <button type="button" class="remove-task-btn" onclick="removeTask(this)">حذف</button>
                                </div>
                            </div>
                            <button type="button" class="add-task-btn" onclick="addTask()">إضافة مهمة</button>
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="files">المرفقات (صور، مستندات)</label>
                            <input class="form-input" id="files" name="files" type="file" multiple>
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="external_links">الروابط الخارجية (كل رابط في سطر منفصل)</label>
                            <textarea class="form-textarea" id="external_links" name="external_links"></textarea>
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="budget">الميزانية</label>
                            <input class="form-input" id="budget" name="budget">
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="expected_attendees">عدد الحضور المتوقع</label>
                            <input class="form-input" id="expected_attendees" name="expected_attendees" type="number">
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="notes">الملاحظات والتعليقات</label>
                            <textarea class="form-textarea" id="notes" name="notes"></textarea>
                        </div>
                        
                        <button type="submit" class="btn" id="submitBtn">إنشاء الفعالية</button>
                    </form>
                </div>
                {% else %}
                <div class="form-section">
                    <div class="permission-notice">
                        ليس لديك صلاحية لإنشاء فعاليات جديدة
                    </div>
                </div>
                {% endif %}
                
                <div class="events-section">
                    <h2 class="section-title">قائمة الفعاليات</h2>
                    <div class="events-grid">
                        {% for event in events %}
                        <div class="event-card" style="--event-color: {{ event_types.get(event.meta.get('event_type', 'other'), event_types['other'])['color'] }}">
                            <div class="event-header">
                                <h3 class="event-title">{{ event.meta.name or 'فعالية بدون اسم' }}</h3>
                                <div class="event-badges">
                                    <span class="event-status status-{{ event.meta.status or 'not_started' }}">
                                        {{ event_statuses.get(event.meta.status, 'لم تبدأ') }}
                                    </span>
                                    <span class="event-type" style="background-color: {{ event_types.get(event.meta.get('event_type', 'other'), event_types['other'])['color'] }}; color: white;">
                                        {{ event_types.get(event.meta.get('event_type', 'other'), event_types['other'])['name'] }}
                                    </span>
                                    <span class="dept-type dept-{{ event.meta.get('dept_type', 'internal') }}">
                                        {{ dept_types.get(event.meta.get('dept_type', 'internal'), dept_types['internal'])['name'] }}
                                    </span>
                                </div>
                            </div>
                            
                            <div class="event-details">
                                <div><strong>التحضير:</strong> {{ event.meta.preparation_start_date or 'غير محدد' }} - {{ event.meta.preparation_end_date or 'غير محدد' }}</div>
                                <div><strong>الفعالية:</strong> {{ event.meta.event_start_date or 'غير محدد' }} - {{ event.meta.event_end_date or 'غير محدد' }}</div>
                                <div><strong>الوقت:</strong> {{ event.meta.start_time or 'غير محدد' }}</div>
                                <div><strong>المكان:</strong> {{ event.meta.location or 'غير محدد' }}</div>
                                <div><strong>المشرف:</strong> {{ event.meta.supervisor or 'غير محدد' }}</div>
                                <div><strong>المنشئ:</strong> {{ event.meta.created_by_name or 'غير محدد' }}</div>
                            </div>
                            <div class="event-meta">
                                <div class="file-stats">
                                    <span>📸 {{ event.file_stats.images }}</span>
                                    <span>📄 {{ event.file_stats.documents }}</span>
                                    <span>📋 {{ event.meta.tasks|length if event.meta.tasks else 0 }}</span>
                                </div>
                                <a href="{{ url_for('event_detail', event_id=event.id) }}" class="event-link">عرض التفاصيل</a>
                            </div>
                        </div>
                        {% endfor %}
                        
                        {% if not events %}
                        <div style="text-align: center; padding: 3rem; color: #718096;">
                            <div style="font-size: 3rem; margin-bottom: 1rem;">📅</div>
                            <p>لا توجد فعاليات مضافة بعد</p>
                            {% if has_permission('create') %}
                            <p>ابدأ بإضافة فعالية جديدة من النموذج على اليسار</p>
                            {% endif %}
                        </div>
                        {% endif %}
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        function addTask() {
            const container = document.getElementById('tasks-container');
            const taskGroup = document.createElement('div');
            taskGroup.className = 'task-input-group';
            taskGroup.innerHTML = `
                <input class="form-input" name="task_name" placeholder="اسم المهمة" style="padding: 0.8rem; font-size: 0.9rem;">
                <input class="form-input" name="task_assignee" placeholder="المسؤول" style="padding: 0.8rem; font-size: 0.9rem;">
                <button type="button" class="remove-task-btn" onclick="removeTask(this)">حذف</button>
            `;
            container.appendChild(taskGroup);
        }
        
        function removeTask(button) {
            button.parentElement.remove();
        }
        
        document.getElementById('eventForm')?.addEventListener('submit', function(e) {
            const submitBtn = document.getElementById('submitBtn');
            submitBtn.disabled = true;
            submitBtn.textContent = 'جاري الإنشاء...';
        });
        
        // Date validation
        document.getElementById('preparation_start_date')?.addEventListener('change', function() {
            const prepEnd = document.getElementById('preparation_end_date');
            if (prepEnd) prepEnd.min = this.value;
        });
        
        document.getElementById('preparation_end_date')?.addEventListener('change', function() {
            const eventStart = document.getElementById('event_start_date');
            if (eventStart) eventStart.min = this.value;
        });
        
        document.getElementById('event_start_date')?.addEventListener('change', function() {
            const eventEnd = document.getElementById('event_end_date');
            if (eventEnd) eventEnd.min = this.value;
        });
    </script>
</body>
</html>
"""

EDIT_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>تعديل الفعالية - {{ meta.name }}</title>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        .form-select{
        appearance:none; -webkit-appearance:none;
        padding-inline-end: 2.25rem;
        background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 20 20' fill='%238A1739'><path d='M5.5 7.5l4.5 4.5 4.5-4.5'/></svg>");
        background-repeat:no-repeat;
        background-position: left .75rem center; /* arrow on left (RTL) */
        background-size: 1rem;
        }
        html[dir="ltr"] .form-select{ background-position: right .75rem center; }

            /* Soft gradient shimmer on body */
        @keyframes bgShift{
        0%{ background-position: 0% 50%; }
        50%{ background-position: 100% 50%; }
        100%{ background-position: 0% 50%; }
        }
        body{
        background: linear-gradient(135deg, var(--primary-500), var(--primary-700));
        background-size: 200% 200%;
        animation: bgShift 18s ease infinite;
        }

        /* Hover lift for cards/buttons */
        .stat-card, .event-card, .user-btn{
        transition: transform .25s ease, box-shadow .25s ease, border-color .25s ease;
        }
        .stat-card:hover, .event-card:hover, .user-btn:hover{
        transform: translateY(-4px);
        box-shadow: 0 14px 36px rgba(0,0,0,.16);
        }

        /* Respect reduced motion */
        @media (prefers-reduced-motion: reduce){
        body{ animation: none; }
        .stat-card, .event-card, .user-btn{ transition: none; }
        }

        :root{
        /* Primary theme (Crimson) */
        --primary-700:#6D122E;
        --primary-600:#7A1534;
        --primary-500:#8A1739; /* requested */
        --primary-400:#A11D46;
        --primary-300:#BF3A61;
        --primary-200:#E4A4B7;
        --primary-100:#F6E7EC;

        /* Neutrals */
        --ink-900:#1F2937;
        --ink-700:#374151;
        --ink-600:#4B5563;
        --ink-500:#6B7280;
        --surface:white;
        --frost:rgba(255,255,255,.95);

        /* Utility */
        --ring: rgba(138,23,57,.18);  /* focus glow */
        --shadow: 0 8px 32px rgba(0,0,0,.12);
        }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Cairo', sans-serif;
            background: linear-gradient(135deg, var(--primary-500) 0%, var(--primary-700) 100%);
            min-height: 100vh; direction: rtl;
        }
        .header {
            background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(10px);
            padding: 1.5rem 0; box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        }
        .container { max-width: 1000px; margin: 0 auto; padding: 0 2rem; }
        .header-content { display: flex; justify-content: space-between; align-items: center; }

        .back-link{ background: var(--primary-500); color:#fff; padding:.75rem 1.5rem; border-radius:10px; text-decoration:none; font-weight:600; transition:all .3s ease; }
        .back-link:hover{ background: var(--primary-600); color:#fff; text-decoration:none; }

        .section-title {
            font-size: 1.8rem; font-weight: 700; color: #2d3748;
            margin-bottom: 2rem; text-align: center;
        }
        .form-group { margin-bottom: 1.5rem; }
        .form-label {
            display: block; font-weight: 600; color: #2d3748;
            margin-bottom: 0.5rem; font-size: 1rem;
        }
        .form-input, .form-select, .form-textarea {
            width: 100%; padding: 1rem; border: 2px solid #e2e8f0;
            border-radius: 12px; font-family: 'Cairo', sans-serif;
            font-size: 1rem; transition: all 0.3s ease;
            background: rgba(255, 255, 255, 0.9);
        }
        .form-input:focus, .form-select:focus, .form-textarea:focus {
            outline: none; border-color: var(--primary-500);
            box-shadow: 0 0 0 3px var(--ring);
        }

        .form-textarea { min-height: 100px; resize: vertical; }
        .btn {
            background: linear-gradient(135deg, var(--primary-500) 0%, var(--primary-700) 100%);
            color: white; border: none; padding: 1rem 2rem;
            border-radius: 12px; font-family: 'Cairo', sans-serif;
            font-size: 1.1rem; font-weight: 600; cursor: pointer;
            transition: all 0.3s ease; width: 100%;
        }
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
        }
        .type-group, .time-group, .date-group {
            display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;
        }
        .task-input-group {
            display: grid; grid-template-columns: 2fr 1fr auto auto;
            gap: 0.5rem; margin-bottom: 0.5rem; align-items: center;
        }
        .task-checkbox { width: 20px; height: 20px; }
        .add-task-btn {
            background: #48bb78; color: white; border: none;
            padding: 0.5rem 1rem; border-radius: 8px; cursor: pointer;
            font-family: 'Cairo', sans-serif; margin-bottom: 1rem;
        }
        .remove-task-btn {
            background: #e53e3e; color: white; border: none;
            padding: 0.5rem; border-radius: 6px;
            cursor: pointer; font-size: 0.8rem;
        }
        .date-section {
            background: #f8f9ff; border: 2px solid #e2e8f0;
            border-radius: 12px; padding: 1.5rem; margin-bottom: 1rem;
        }
        .date-section-title {
            font-size: 1.1rem; font-weight: 600; color: #2d3748;
            margin-bottom: 1rem; text-align: center;
        }
    </style>
</head>
<body>
    <div class="header">
        <div class="container">
            <div class="header-content">
                <a href="{{ url_for('event_detail', event_id=event_id) }}" class="back-link">← العودة للفعالية</a>
                <h1 style="font-size: 1.5rem; color: #2d3748; font-weight: 700;">تعديل الفعالية</h1>
                <div></div>
            </div>
        </div>
    </div>
    
    <div class="main-content">
        <div class="container">
            <div class="form-section">
                <h2 class="section-title">تعديل بيانات الفعالية</h2>
                <form method="post">
                    <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
                    <div class="form-group">
                        <label class="form-label" for="name">اسم الفعالية *</label>
                        <input class="form-input" id="name" name="name" value="{{ meta.name or '' }}" required>
                    </div>
                    
                    <div class="type-group">
                        <div class="form-group">
                            <label class="form-label" for="event_type">نوع الفعالية</label>
                            <select class="form-select" id="event_type" name="event_type">
                                {% for key, value in event_types.items() %}
                                    <option value="{{ key }}" {{ 'selected' if meta.event_type == key else '' }}>{{ value.name }}</option>
                                {% endfor %}
                            </select>
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="dept_type">الجهة المسؤولة</label>
                            <select class="form-select" id="dept_type" name="dept_type">
                                {% for key, value in dept_types.items() %}
                                    <option value="{{ key }}" {{ 'selected' if meta.dept_type == key else '' }}>{{ value.name }}</option>
                                {% endfor %}
                            </select>
                        </div>
                    </div>
                    
                    <!-- Preparation Period -->
                    <div class="date-section">
                        <div class="date-section-title">🛠️ فترة التحضير</div>
                        <div class="date-group">
                            <div class="form-group">
                                <label class="form-label" for="preparation_start_date">تاريخ بداية التحضير</label>
                                <input class="form-input" id="preparation_start_date" name="preparation_start_date" type="date" value="{{ meta.preparation_start_date or '' }}">
                            </div>
                            <div class="form-group">
                                <label class="form-label" for="preparation_end_date">تاريخ انتهاء التحضير</label>
                                <input class="form-input" id="preparation_end_date" name="preparation_end_date" type="date" value="{{ meta.preparation_end_date or '' }}">
                            </div>
                        </div>
                    </div>
                    
                    <!-- Event Period -->
                    <div class="date-section">
                        <div class="date-section-title">🎯 فترة الفعالية</div>
                        <div class="date-group">
                            <div class="form-group">
                                <label class="form-label" for="event_start_date">تاريخ بداية الفعالية</label>
                                <input class="form-input" id="event_start_date" name="event_start_date" type="date" value="{{ meta.event_start_date or '' }}">
                            </div>
                            <div class="form-group">
                                <label class="form-label" for="event_end_date">تاريخ انتهاء الفعالية</label>
                                <input class="form-input" id="event_end_date" name="event_end_date" type="date" value="{{ meta.event_end_date or '' }}">
                            </div>
                        </div>
                        
                        <div class="time-group">
                            <div class="form-group">
                                <label class="form-label" for="start_time">وقت البداية</label>
                                <input class="form-input" id="start_time" name="start_time" type="time" value="{{ meta.start_time or '' }}">
                            </div>
                            <div class="form-group">
                                <label class="form-label" for="end_time">وقت النهاية</label>
                                <input class="form-input" id="end_time" name="end_time" type="time" value="{{ meta.end_time or '' }}">
                            </div>
                        </div>
                    </div>
                    
                    <div class="form-group">
                        <label class="form-label" for="location">مكان الفعالية</label>
                        <input class="form-input" id="location" name="location" value="{{ meta.location or '' }}">
                    </div>
                    
                    <div class="form-group">
                        <label class="form-label" for="organizing_body">الجهة المنظمة</label>
                        <input class="form-input" id="organizing_body" name="organizing_body" value="{{ meta.organizing_body or '' }}">
                    </div>
                    
                    <div class="form-group">
                        <label class="form-label" for="supervisor">المشرف</label>
                        <input class="form-input" id="supervisor" name="supervisor" value="{{ meta.supervisor or '' }}">
                    </div>
                    
                    <div class="form-group">
                        <label class="form-label" for="status">حالة الفعالية</label>
                        <select class="form-select" id="status" name="status">
                            {% for key, value in event_statuses.items() %}
                                <option value="{{ key }}" {{ 'selected' if meta.status == key else '' }}>{{ value }}</option>
                            {% endfor %}
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label class="form-label" for="description">وصف مختصر للفعالية</label>
                        <textarea class="form-textarea" id="description" name="description">{{ meta.description or '' }}</textarea>
                    </div>
                    
                    <div class="form-group">
                        <label class="form-label">المهام والمسؤوليات</label>
                        <div id="tasks-container">
                            {% for task in meta.tasks or [] %}
                            <div class="task-input-group">
                                <input class="form-input" name="task_name" value="{{ task.name }}" placeholder="اسم المهمة" style="padding: 0.8rem; font-size: 0.9rem;">
                                <input class="form-input" name="task_assignee" value="{{ task.assignee or '' }}" placeholder="المسؤول" style="padding: 0.8rem; font-size: 0.9rem;">
                                <input type="checkbox" name="task_completed" value="task_{{ loop.index0 }}" class="task-checkbox" {{ 'checked' if task.completed else '' }}>
                                <button type="button" class="remove-task-btn" onclick="removeTask(this)">حذف</button>
                            </div>
                            {% endfor %}
                            {% if not meta.tasks %}
                            <div class="task-input-group">
                                <input class="form-input" name="task_name" placeholder="اسم المهمة" style="padding: 0.8rem; font-size: 0.9rem;">
                                <input class="form-input" name="task_assignee" placeholder="المسؤول" style="padding: 0.8rem; font-size: 0.9rem;">
                                <input type="checkbox" name="task_completed" value="task_0" class="task-checkbox">
                                <button type="button" class="remove-task-btn" onclick="removeTask(this)">حذف</button>
                            </div>
                            {% endif %}
                        </div>
                        <button type="button" class="add-task-btn" onclick="addTask()">إضافة مهمة</button>
                    </div>
                    
                    <div class="form-group">
                        <label class="form-label" for="external_links">الروابط الخارجية (كل رابط في سطر منفصل)</label>
                        <textarea class="form-textarea" id="external_links" name="external_links">{{ (meta.external_links or [])|join('\n') }}</textarea>
                    </div>
                    
                    <div class="form-group">
                        <label class="form-label" for="budget">الميزانية</label>
                        <input class="form-input" id="budget" name="budget" value="{{ meta.budget or '' }}">
                    </div>
                    
                    <div class="form-group">
                        <label class="form-label" for="expected_attendees">عدد الحضور المتوقع</label>
                        <input class="form-input" id="expected_attendees" name="expected_attendees" value="{{ meta.expected_attendees or '' }}">
                    </div>
                    
                    <div class="form-group">
                        <label class="form-label" for="notes">الملاحظات والتعليقات</label>
                        <textarea class="form-textarea" id="notes" name="notes">{{ meta.notes or '' }}</textarea>
                    </div>
                    
                    <button type="submit" class="btn">حفظ التغييرات</button>
                </form>
            </div>
        </div>
    </div>
    
    <script>
        let taskCounter = {{ meta.tasks|length if meta.tasks else 1 }};
        
        function addTask() {
            const container = document.getElementById('tasks-container');
            const taskGroup = document.createElement('div');
            taskGroup.className = 'task-input-group';
            taskGroup.innerHTML = `
                <input class="form-input" name="task_name" placeholder="اسم المهمة" style="padding: 0.8rem; font-size: 0.9rem;">
                <input class="form-input" name="task_assignee" placeholder="المسؤول" style="padding: 0.8rem; font-size: 0.9rem;">
                <input type="checkbox" name="task_completed" value="task_${taskCounter}" class="task-checkbox">
                <button type="button" class="remove-task-btn" onclick="removeTask(this)">حذف</button>
            `;
            container.appendChild(taskGroup);
            taskCounter++;
        }
        
        function removeTask(button) {
            button.parentElement.remove();
        }
        
        // Date validation
        document.getElementById('preparation_start_date')?.addEventListener('change', function() {
            const prepEnd = document.getElementById('preparation_end_date');
            if (prepEnd) prepEnd.min = this.value;
        });
        
        document.getElementById('preparation_end_date')?.addEventListener('change', function() {
            const eventStart = document.getElementById('event_start_date');
            if (eventStart) eventStart.min = this.value;
        });
        
        document.getElementById('event_start_date')?.addEventListener('change', function() {
            const eventEnd = document.getElementById('event_end_date');
            if (eventEnd) eventEnd.min = this.value;
        });
    </script>
</body>
</html>
"""

USER_MANAGEMENT_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>إدارة المستخدمين - نظام إدارة الفعاليات</title>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>

        /* Soft gradient shimmer on body */
        @keyframes bgShift{
        0%{ background-position: 0% 50%; }
        50%{ background-position: 100% 50%; }
        100%{ background-position: 0% 50%; }
        }
        body{
        background: linear-gradient(135deg, var(--primary-500), var(--primary-700));
        background-size: 200% 200%;
        animation: bgShift 18s ease infinite;
        }

        /* Hover lift for cards/buttons */
        .stat-card, .event-card, .user-btn{
        transition: transform .25s ease, box-shadow .25s ease, border-color .25s ease;
        }
        .stat-card:hover, .event-card:hover, .user-btn:hover{
        transform: translateY(-4px);
        box-shadow: 0 14px 36px rgba(0,0,0,.16);
        }

        /* Respect reduced motion */
        @media (prefers-reduced-motion: reduce){
        body{ animation: none; }
        .stat-card, .event-card, .user-btn{ transition: none; }
        }

        :root{
        /* Primary theme (Crimson) */
        --primary-700:#6D122E;
        --primary-600:#7A1534;
        --primary-500:#8A1739; /* requested */
        --primary-400:#A11D46;
        --primary-300:#BF3A61;
        --primary-200:#E4A4B7;
        --primary-100:#F6E7EC;

        /* Neutrals */
        --ink-900:#1F2937;
        --ink-700:#374151;
        --ink-600:#4B5563;
        --ink-500:#6B7280;
        --surface:white;
        --frost:rgba(255,255,255,.95);

        /* Utility */
        --ring: rgba(138,23,57,.18);  /* focus glow */
        --shadow: 0 8px 32px rgba(0,0,0,.12);
        }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Cairo', sans-serif;
            background: linear-gradient(135deg, var(--primary-500) 0%, var(--primary-700) 100%);
            min-height: 100vh; direction: rtl;
        }
        .header {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px); padding: 1.5rem 0;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        }
        .container { max-width: 1400px; margin: 0 auto; padding: 0 2rem; }
        .header-content { display: flex; justify-content: space-between; align-items: center; }
        .back-link{ background: var(--primary-500); color:#fff; padding:.75rem 1.5rem; border-radius:10px; text-decoration:none; font-weight:600; transition:all .3s ease; }
        .back-link:hover{ background: var(--primary-600); color:#fff; text-decoration:none; }

        .form-section, .users-section {
            background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(10px);
            border-radius: 20px; padding: 2.5rem; box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        }
        .section-title {
            font-size: 1.8rem; font-weight: 700; color: #2d3748;
            margin-bottom: 2rem; text-align: center;
        }
        .form-group { margin-bottom: 1.5rem; }
        .form-label {
            display: block; font-weight: 600; color: #2d3748;
            margin-bottom: 0.5rem; font-size: 1rem;
        }
        .form-input, .form-select {
            width: 100%; padding: 1rem; border: 2px solid #e2e8f0;
            border-radius: 12px; font-family: 'Cairo', sans-serif;
            font-size: 1rem; transition: all 0.3s ease;
            background: rgba(255, 255, 255, 0.9);
        }
        .form-input:focus, .form-select:focus {
            outline: none; border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        .btn {
            background: linear-gradient(135deg, var(--primary-500) 0%, var(--primary-700) 100%);
            color: white; border: none; padding: 1rem 2rem;
            border-radius: 12px; font-family: 'Cairo', sans-serif;
            font-size: 1.1rem; font-weight: 600; cursor: pointer;
            transition: all 0.3s ease; width: 100%;
        }
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
        }
        .users-grid { display: grid; gap: 1.5rem; }
        .user-card {
            background: linear-gradient(135deg, #f7fafc 0%, #edf2f7 100%);
            border: 2px solid #e2e8f0; border-radius: 16px;
            padding: 1.5rem; transition: all 0.3s ease;
        }
        .user-card:hover { border-color: #667eea; transform: translateY(-3px); }
        .user-header {
            display: flex; justify-content: space-between;
            align-items: flex-start; margin-bottom: 1rem;
        }
        .user-name { font-size: 1.3rem; font-weight: 700; color: #2d3748; }
        .user-role {
            padding: 0.3rem 0.8rem; border-radius: 15px;
            font-size: 0.8rem; font-weight: 600; text-align: center;
        }
        .role-admin { background: #fed7d7; color: #c53030; }
        .role-coordinator { background: #fef5e7; color: #d69e2e; }
        .role-creator { background: #e2e8f0; color: #4a5568; }
        .role-viewer { background: #c6f6d5; color: #2f855a; }
        .user-details { color: #4a5568; font-size: 0.95rem; line-height: 1.5; }
        .flash {
            padding: 1rem 1.5rem; border-radius: 12px;
            margin-bottom: 2rem; font-weight: 600;
        }
.flash.success { background: #c6f6d5; color: #2f855a; border: 2px solid #9ae6b4; }
        .flash.error { background: #fed7d7; color: #c53030; border: 2px solid #feb2b2; }
        @media (max-width: 1200px) { .content-grid { grid-template-columns: 1fr; } }
    </style>
</head>
<body>
    <div class="header">
        <div class="container">
            <div class="header-content">
                <a href="{{ url_for('index') }}" class="back-link">← العودة للرئيسية</a>
                <h1 style="font-size: 1.5rem; color: #2d3748; font-weight: 700;">إدارة المستخدمين</h1>
                <div></div>
            </div>
        </div>
    </div>
    
    <div class="main-content">
        <div class="container">
            {% with messages = get_flashed_messages(with_categories=true) %}
                {% if messages %}
                    {% for category, msg in messages %}
                        <div class="flash {{ category }}">{{ msg }}</div>
                    {% endfor %}
                {% endif %}
            {% endwith %}
            
            <div class="content-grid">
                <div class="form-section">
                    <h2 class="section-title">إضافة مستخدم جديد</h2>
                    <form method="post" action="{{ url_for('create_user_route') }}">
                        <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
                        <div class="form-group">
                            <label class="form-label" for="username">اسم المستخدم *</label>
                            <input class="form-input" id="username" name="username" required>
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="password">كلمة المرور *</label>
                            <input class="form-input" id="password" name="password" type="password" required>
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="full_name">الاسم الكامل *</label>
                            <input class="form-input" id="full_name" name="full_name" required>
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="email">البريد الإلكتروني *</label>
                            <input class="form-input" id="email" name="email" type="email" required>
                        </div>
                        
                        <div class="form-group">
                            <label class="form-label" for="role">الدور *</label>
                            <select class="form-select" id="role" name="role" required>
                                {% for key, value in user_roles.items() %}
                                    <option value="{{ key }}">{{ value.name }}</option>
                                {% endfor %}
                            </select>
                        </div>
                        
                        <button type="submit" class="btn">إنشاء المستخدم</button>
                    </form>
                </div>
                
                <div class="users-section">
                    <h2 class="section-title">قائمة المستخدمين</h2>
                    <div class="users-grid">
                        {% for user in users %}
                        <div class="user-card">
                            <div class="user-header">
                                <div class="user-name">{{ user.full_name }}</div>
                                <span class="user-role role-{{ user.role }}">
                                    {{ user_roles.get(user.role, {}).get('name', user.role) }}
                                </span>
                            </div>
                            <div class="user-details">
                                <div><strong>اسم المستخدم:</strong> {{ user.username }}</div>
                                <div><strong>البريد:</strong> {{ user.email }}</div>
                                <div><strong>تاريخ الإنشاء:</strong> {{ user.created_at[:10] if user.created_at else 'غير محدد' }}</div>
                                {% if user.last_login %}
                                <div><strong>آخر دخول:</strong> {{ user.last_login[:19].replace('T', ' في ') }}</div>
                                {% else %}
                                <div><strong>آخر دخول:</strong> لم يسجل دخول بعد</div>
                                {% endif %}
                            </div>
                        </div>
                        {% endfor %}
                    </div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>
"""

CALENDAR_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>التقويم - نظام إدارة الفعاليات</title>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link href='https://cdnjs.cloudflare.com/ajax/libs/fullcalendar/6.1.8/index.global.min.css' rel='stylesheet' />
    <script src='https://cdnjs.cloudflare.com/ajax/libs/fullcalendar/6.1.8/index.global.min.js'></script>
    <style>

        /* Soft gradient shimmer on body */
        @keyframes bgShift{
        0%{ background-position: 0% 50%; }
        50%{ background-position: 100% 50%; }
        100%{ background-position: 0% 50%; }
        }
        body{
        background: linear-gradient(135deg, var(--primary-500), var(--primary-700));
        background-size: 200% 200%;
        animation: bgShift 18s ease infinite;
        }

        /* Hover lift for cards/buttons */
        .stat-card, .event-card, .user-btn{
        transition: transform .25s ease, box-shadow .25s ease, border-color .25s ease;
        }
        .stat-card:hover, .event-card:hover, .user-btn:hover{
        transform: translateY(-4px);
        box-shadow: 0 14px 36px rgba(0,0,0,.16);
        }

        /* Respect reduced motion */
        @media (prefers-reduced-motion: reduce){
        body{ animation: none; }
        .stat-card, .event-card, .user-btn{ transition: none; }
        }

        :root{
        /* Primary theme (Crimson) */
        --primary-700:#6D122E;
        --primary-600:#7A1534;
        --primary-500:#8A1739; /* requested */
        --primary-400:#A11D46;
        --primary-300:#BF3A61;
        --primary-200:#E4A4B7;
        --primary-100:#F6E7EC;

        /* Neutrals */
        --ink-900:#1F2937;
        --ink-700:#374151;
        --ink-600:#4B5563;
        --ink-500:#6B7280;
        --surface:white;
        --frost:rgba(255,255,255,.95);

        /* Utility */
        --ring: rgba(138,23,57,.18);  /* focus glow */
        --shadow: 0 8px 32px rgba(0,0,0,.12);
        }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: 'Cairo', sans-serif; 
            background: linear-gradient(135deg, var(--primary-500) 0%, var(--primary-700) 100%); 
            min-height: 100vh; direction: rtl; 
        }
        .header {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            padding: 2rem 0;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        }
        .container { max-width: 1400px; margin: 0 auto; padding: 0 2rem; }
        .header-content { display: flex; justify-content: space-between; align-items: center; }
        .main-title { font-size: 2.5rem; font-weight: 700; color: #2d3748; margin-bottom: 0.5rem; }
        .subtitle { font-size: 1.2rem; color: #4a5568; font-weight: 400; }
        .view-toggle { display: flex; gap: 0.5rem; background: #f7fafc; border-radius: 12px; padding: 0.5rem; }
        .view-btn { 
            padding: 0.75rem 1.5rem; border: none; border-radius: 8px; font-family: 'Cairo', sans-serif; 
            font-weight: 600; text-decoration: none; transition: all 0.3s ease; cursor: pointer; 
        }
        .view-btn.active { background: #667eea; color: white; box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3); }
        .view-btn:not(.active) { background: transparent; color: #4a5568; }
        .user-info { background: #f7fafc; border-radius: 12px; padding: 1rem; text-align: center; min-width: 200px; }
        .user-name { font-weight: 700; color: #2d3748; margin-bottom: 0.5rem; }
        .user-role { font-size: 0.9rem; color: #4a5568; margin-bottom: 1rem; }
        .user-actions { display: flex; gap: 0.5rem; justify-content: center; }
        .user-btn { 
            padding: 0.5rem 1rem; border: none; border-radius: 8px; font-family: 'Cairo', sans-serif; 
            font-size: 0.9rem; font-weight: 600; text-decoration: none; cursor: pointer; 
            transition: all 0.3s ease; 
        }
        .logout-btn { background: #e53e3e; color: white; }
        .user-btn:hover { transform: translateY(-2px); text-decoration: none; color: white; }
        .dashboard { padding: 3rem 0; }
        .calendar-section { 
            background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(10px); 
            border-radius: 20px; padding: 2.5rem; box-shadow: 0 8px 32px rgba(0,0,0,0.1); margin-bottom: 2rem; 
        }
        .section-title { 
            font-size: 1.8rem; font-weight: 700; color: #2d3748; 
            margin-bottom: 2rem; text-align: center; 
        }
        #calendar { 
            background: white; border-radius: 15px; padding: 1.5rem; 
            box-shadow: 0 4px 15px rgba(0,0,0,0.1); 
        }
        .fc { direction: ltr; }
        .fc-toolbar { direction: rtl; }
        .fc-toolbar-title { font-family: 'Cairo', sans-serif; font-weight: 700; }
        .fc-button { font-family: 'Cairo', sans-serif; }
        .fc-event { 
            font-family: 'Cairo', sans-serif; border-radius: 8px; border: none !important; 
            font-size: 0.85rem; padding: 2px 6px; 
        }
        .fc-daygrid-event { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
        .legend {
            display: flex; justify-content: center; flex-wrap: wrap; 
            gap: 2rem; margin-top: 2rem; padding-top: 2rem; 
            border-top: 2px solid #e2e8f0;
        }
        .legend-item {
            display: flex; align-items: center; gap: 0.5rem;
            padding: 0.5rem 1rem; border-radius: 8px; background: #f7fafc;
        }
        .legend-color {
            width: 16px; height: 16px; border-radius: 4px;
        }
    </style>
</head>
<body>
    <div class="header">
        <div class="container">
            <div class="header-content">
                <div class="view-toggle">
                    <a href="?view=list" class="view-btn">📋 قائمة الفعاليات</a>
                    <a href="?view=calendar" class="view-btn active">📅 التقويم</a>
                </div>
                <div style="text-align: center; flex: 1;">
                    <h1 class="main-title">نظام إدارة الفعاليات</h1>
                    <p class="subtitle">قسم الفعاليات والبرامج الجامعية 2025</p>
                </div>
                <div class="user-info">
                    <div class="user-name">{{ g.user.full_name }}</div>
                    <div class="user-role">{{ user_roles.get(g.user.role, {}).get('name', g.user.role) }}</div>
                    <div class="user-actions">
                        {% if has_permission('manage_users') %}
                        <a href="{{ url_for('manage_users') }}" class="user-btn manage-btn" style="background: #48bb78; color: white;">إدارة المستخدمين</a>
                        {% endif %}
                        <a href="{{ url_for('logout') }}" class="user-btn logout-btn">تسجيل الخروج</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <div class="dashboard">
        <div class="container">
            <div class="calendar-section">
                <h2 class="section-title">تقويم الفعاليات</h2>
                <div id='calendar'></div>
                
                <div class="legend">
                    <div class="legend-item">
                        <div class="legend-color" style="background: #fef5e7;"></div>
                        <span>فترة التحضير</span>
                    </div>
                    {% for key, value in event_types.items() %}
                    <div class="legend-item">
                        <div class="legend-color" style="background: {{ value.color }};"></div>
                        <span>{{ value.name }}</span>
                    </div>
                    {% endfor %}
                </div>
            </div>
        </div>
    </div>
    
    <script>
        document.addEventListener('DOMContentLoaded', function() {
            var calendarEl = document.getElementById('calendar');
            var calendar = new FullCalendar.Calendar(calendarEl, {
                initialView: 'dayGridMonth',
                locale: 'ar',
                direction: 'rtl',
                headerToolbar: {
                    left: 'prev,next today',
                    center: 'title',
                    right: 'dayGridMonth,timeGridWeek,listWeek'
                },
                buttonText: {
                    today: 'اليوم',
                    month: 'شهر',
                    week: 'أسبوع',
                    list: 'قائمة'
                },
                events: {{ calendar_events|tojson }},
                eventClick: function(info) {
                    if (!info.event.extendedProps.is_preparation) {
                        window.location.href = '/events/' + info.event.id;
                    } else {
                        // For preparation events, go to the main event
                        var mainEventId = info.event.extendedProps.event_id;
                        if (mainEventId) {
                            window.location.href = '/events/' + mainEventId;
                        }
                    }
                },
                eventMouseEnter: function(info) {
                    info.el.style.cursor = 'pointer';
                }
            });
            calendar.render();
        });
    </script>
</body>
</html>
"""

DETAIL_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{{ meta.name }} - تفاصيل الفعالية</title>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>

        /* Soft gradient shimmer on body */
        @keyframes bgShift{
        0%{ background-position: 0% 50%; }
        50%{ background-position: 100% 50%; }
        100%{ background-position: 0% 50%; }
        }
        body{
        background: linear-gradient(135deg, var(--primary-500), var(--primary-700));
        background-size: 200% 200%;
        animation: bgShift 18s ease infinite;
        }

        /* Hover lift for cards/buttons */
        .stat-card, .event-card, .user-btn{
        transition: transform .25s ease, box-shadow .25s ease, border-color .25s ease;
        }
        .stat-card:hover, .event-card:hover, .user-btn:hover{
        transform: translateY(-4px);
        box-shadow: 0 14px 36px rgba(0,0,0,.16);
        }

        /* Respect reduced motion */
        @media (prefers-reduced-motion: reduce){
        body{ animation: none; }
        .stat-card, .event-card, .user-btn{ transition: none; }
        }

        :root{
        /* Primary theme (Crimson) */
        --primary-700:#6D122E;
        --primary-600:#7A1534;
        --primary-500:#8A1739; /* requested */
        --primary-400:#A11D46;
        --primary-300:#BF3A61;
        --primary-200:#E4A4B7;
        --primary-100:#F6E7EC;

        /* Neutrals */
        --ink-900:#1F2937;
        --ink-700:#374151;
        --ink-600:#4B5563;
        --ink-500:#6B7280;
        --surface:white;
        --frost:rgba(255,255,255,.95);

        /* Utility */
        --ring: rgba(138,23,57,.18);  /* focus glow */
        --shadow: 0 8px 32px rgba(0,0,0,.12);
        }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Cairo', sans-serif;
            background: linear-gradient(135deg, var(--primary-500) 0%, var(--primary-700) 100%);
            min-height: 100vh; direction: rtl;
        }
        .header {
            background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(10px);
            padding: 1.5rem 0; box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        }
        .container { max-width: 1400px; margin: 0 auto; padding: 0 2rem; }
        .header-content { display: flex; justify-content: space-between; align-items: center; }
        .back-link{ background: var(--primary-500); color:#fff; padding:.75rem 1.5rem; border-radius:10px; text-decoration:none; font-weight:600; transition:all .3s ease; }
        .back-link:hover{ background: var(--primary-600); color:#fff; text-decoration:none; }

        .edit-btn { background: #48bb78; color: white; }
        .delete-btn { background: #e53e3e; color: white; }
        .action-btn:hover { transform: translateY(-2px); text-decoration: none; color: white; }
        .main-content { padding: 3rem 0; }
        .event-header {
            background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(10px);
            border-radius: 20px; padding: 2.5rem; margin-bottom: 2rem;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        }
        .event-title { font-size: 2.5rem; font-weight: 700; color: #2d3748; margin-bottom: 1rem; }
        .event-badges { display: flex; gap: 1rem; margin-bottom: 2rem; flex-wrap: wrap; }
        .badge {
            padding: 0.5rem 1rem; border-radius: 20px;
            font-size: 0.9rem; font-weight: 600;
        }
        .status-not_started { background: #fed7d7; color: #c53030; }
        .status-preparation { background: #fef5e7; color: #d69e2e; }
        .status-in_progress { background: #bee3f8; color: #2b6cb0; }
        .status-completed { background: #c6f6d5; color: #2f855a; }
        .status-postponed { background: #e2e8f0; color: #4a5568; }
        .status-cancelled { background: #feb2b2; color: #e53e3e; }
        .info-grid {
            display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem; margin-bottom: 2rem;
        }
        .info-section {
            background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(10px);
            border-radius: 20px; padding: 2rem; box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        }
        .section-title { font-size: 1.5rem; font-weight: 700; color: #2d3748; margin-bottom: 1.5rem; }
        .info-item { margin-bottom: 1rem; }
        .info-label { font-weight: 600; color: #4a5568; margin-bottom: 0.25rem; }
        .info-value { color: #2d3748; }
        .timeline-section {
            background: #f8f9ff; border: 2px solid #e2e8f0;
            border-radius: 12px; padding: 1.5rem; margin-bottom: 1rem;
        }
        .timeline-title {
            font-size: 1.2rem; font-weight: 600; color: #2d3748;
            margin-bottom: 1rem; text-align: center;
        }
        .timeline-item {
            display: flex; justify-content: space-between;
            padding: 0.5rem 0; border-bottom: 1px solid #e2e8f0;
        }
        .timeline-item:last-child { border-bottom: none; }
        .tasks-list { list-style: none; }
        .task-item {
            display: flex; align-items: center; gap: 0.75rem;
            padding: 0.75rem; background: #f7fafc; border-radius: 8px; margin-bottom: 0.5rem;
        }
        .task-checkbox {
            width: 18px; height: 18px; border: 2px solid #e2e8f0;
            border-radius: 4px; cursor: pointer; transition: all 0.3s ease;
            display: flex; align-items: center; justify-content: center;
        }
        .task-checkbox.completed { background: #48bb78; border-color: #48bb78; color: white; }
        .task-name { flex: 1; }
        .task-assignee { font-size: 0.9rem; color: #4a5568; }
        .progress-bar {
            background: #e2e8f0; border-radius: 10px; height: 20px;
            overflow: hidden; margin: 1rem 0;
        }
        .progress-fill {
            height: 100%; background: linear-gradient(90deg, #48bb78, #38a169);
            transition: width 0.3s ease;
        }
        .progress-text { text-align: center; margin-top: 0.5rem; color: #4a5568; }
        .files-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 1rem; }
        .file-item {
            background: #f7fafc; border: 2px solid #e2e8f0; border-radius: 12px;
            padding: 1rem; text-align: center; transition: all 0.3s ease;
        }
        .file-item:hover { border-color: var(--primary-500); }
        .file-icon { font-size: 2rem; margin-bottom: 0.5rem; }
        .file-name { font-size: 0.9rem; color: #2d3748; margin-bottom: 0.5rem; word-break: break-word; }
        .file-actions { display: flex; gap: 0.5rem; justify-content: center; }
        .file-btn {
            padding: 0.25rem 0.5rem; border: none; border-radius: 6px;
            font-size: 0.8rem; font-weight: 600; cursor: pointer;
            text-decoration: none; transition: all 0.3s ease;
        }
        .view-btn { background: #667eea; color: white; }
        .download-btn { background: #48bb78; color: white; }
        .file-btn:hover { text-decoration: none; color: white; }
    </style>
</head>
<body>
    <div class="header">
        <div class="container">
            <div class="header-content">
                <a href="{{ url_for('index') }}" class="back-link">← العودة للرئيسية</a>
                <div class="event-actions">
                    {% if can_edit %}
                    <a href="{{ url_for('edit_event', event_id=event_id) }}" class="action-btn edit-btn">تعديل</a>
                    {% endif %}
                    {% if has_permission('delete') %}
                    <form method="post" action="{{ url_for('delete_event', event_id=event_id) }}" style="display: inline;"
                          onsubmit="return confirm('هل أنت متأكد من حذف هذه الفعالية؟')">
                            <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
                        <button type="submit" class="action-btn delete-btn">حذف</button>
                    </form>
                    {% endif %}
                </div>
            </div>
        </div>
    </div>
    
    <div class="main-content">
        <div class="container">
            <div class="event-header">
                <h1 class="event-title">{{ meta.name or 'فعالية بدون اسم' }}</h1>
                <div class="event-badges">
                    <span class="badge status-{{ meta.status or 'not_started' }}">
                        {{ event_statuses.get(meta.status, 'لم تبدأ') }}
                    </span>
                    <span class="badge" style="background-color: {{ event_types.get(meta.get('event_type', 'other'), event_types['other'])['color'] }}; color: white;">
                        {{ event_types.get(meta.get('event_type', 'other'), event_types['other'])['name'] }}
                    </span>
                    <span class="badge" style="background: #e2e8f0; color: #4a5568;">
                        {{ dept_types.get(meta.get('dept_type', 'internal'), dept_types['internal'])['name'] }}
                    </span>
                </div>
                
                {% if meta.description %}
                <p style="font-size: 1.1rem; color: #4a5568; line-height: 1.6;">{{ meta.description }}</p>
                {% endif %}
                
                <!-- Timeline Section -->
                <div style="margin-top: 2rem;">
                    {% if meta.preparation_start_date or meta.preparation_end_date %}
                    <div class="timeline-section">
                        <div class="timeline-title">🛠️ فترة التحضير</div>
                        <div class="timeline-item">
                            <span><strong>بداية التحضير:</strong></span>
                            <span>{{ meta.preparation_start_date or 'غير محدد' }}</span>
                        </div>
                        <div class="timeline-item">
                            <span><strong>انتهاء التحضير:</strong></span>
                            <span>{{ meta.preparation_end_date or 'غير محدد' }}</span>
                        </div>
                    </div>
                    {% endif %}
                    
                    {% if meta.event_start_date or meta.event_end_date %}
                    <div class="timeline-section">
                        <div class="timeline-title">🎯 فترة الفعالية</div>
                        <div class="timeline-item">
                            <span><strong>بداية الفعالية:</strong></span>
                            <span>{{ meta.event_start_date or 'غير محدد' }}</span>
                        </div>
                        <div class="timeline-item">
                            <span><strong>انتهاء الفعالية:</strong></span>
                            <span>{{ meta.event_end_date or 'غير محدد' }}</span>
                        </div>
                        {% if meta.start_time or meta.end_time %}
                        <div class="timeline-item">
                            <span><strong>الوقت:</strong></span>
                            <span>{{ meta.start_time or 'غير محدد' }} - {{ meta.end_time or 'غير محدد' }}</span>
                        </div>
                        {% endif %}
                    </div>
                    {% endif %}
                </div>
            </div>
            
            <div class="info-grid">
                <div class="info-section">
                    <h2 class="section-title">معلومات أساسية</h2>
                    <div class="info-item">
                        <div class="info-label">المكان:</div>
                        <div class="info-value">{{ meta.location or 'غير محدد' }}</div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">الجهة المنظمة:</div>
                        <div class="info-value">{{ meta.organizing_body or 'غير محدد' }}</div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">المشرف:</div>
                        <div class="info-value">{{ meta.supervisor or 'غير محدد' }}</div>
                    </div>
                    {% if meta.budget %}
                    <div class="info-item">
                        <div class="info-label">الميزانية:</div>
                        <div class="info-value">{{ meta.budget }}</div>
                    </div>
                    {% endif %}
                    {% if meta.expected_attendees %}
                    <div class="info-item">
                        <div class="info-label">عدد الحضور المتوقع:</div>
                        <div class="info-value">{{ meta.expected_attendees }}</div>
                    </div>
                    {% endif %}
                </div>
                
                <div class="info-section">
                    <h2 class="section-title">معلومات إضافية</h2>
                    <div class="info-item">
                        <div class="info-label">المنشئ:</div>
                        <div class="info-value">{{ meta.created_by_name or meta.created_by or 'غير محدد' }}</div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">آخر تحديث بواسطة:</div>
                        <div class="info-value">{{ meta.updated_by_name or meta.updated_by or 'غير محدد' }}</div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">تاريخ الإنشاء:</div>
                        <div class="info-value">{{ meta.created_at[:19].replace('T', ' في ') if meta.created_at else 'غير محدد' }}</div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">آخر تحديث:</div>
                        <div class="info-value">{{ meta.updated_at[:19].replace('T', ' في ') if meta.updated_at else 'غير محدد' }}</div>
                    </div>
                </div>
                
                {% if meta.tasks %}
                <div class="info-section">
                    <h2 class="section-title">المهام والمسؤوليات</h2>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: {{ progress }}%"></div>
                    </div>
                    <div class="progress-text">{{ completed_tasks }} من {{ total_tasks }} مهام مكتملة ({{ "%.1f"|format(progress) }}%)</div>
                    
                    <ul class="tasks-list">
                        {% for task in meta.tasks %}
                        <li class="task-item">
                            <div class="task-checkbox {{ 'completed' if task.completed else '' }}" 
                                 onclick="toggleTask({{ loop.index0 }}, this)"
                                 data-task-index="{{ loop.index0 }}">
                                {% if task.completed %}✓{% endif %}
                            </div>
                            <div class="task-name" style="{{ 'text-decoration: line-through; opacity: 0.6;' if task.completed else '' }}">
                                {{ task.name }}
                            </div>
                            {% if task.assignee %}
                            <div class="task-assignee">{{ task.assignee }}</div>
                            {% endif %}
                        </li>
                        {% endfor %}
                    </ul>
                </div>
                {% endif %}
                
                {% if meta.external_links %}
                <div class="info-section">
                    <h2 class="section-title">الروابط الخارجية</h2>
                    {% for link in meta.external_links %}
                    <div class="info-item">
                        <a href="{{ link }}" target="_blank" style="color: #667eea; text-decoration: none;">{{ link }}</a>
                    </div>
                    {% endfor %}
                </div>
                {% endif %}
                
                {% if meta.notes %}
                <div class="info-section">
                    <h2 class="section-title">الملاحظات والتعليقات</h2>
                    <div style="background: #f7fafc; padding: 1rem; border-radius: 8px; white-space: pre-wrap;">{{ meta.notes }}</div>
                </div>
                {% endif %}
            </div>
            
            {% if files_by_type.images or files_by_type.documents or files_by_type.other %}
            <div class="info-section" style="margin-bottom: 2rem;">
                <h2 class="section-title">المرفقات</h2>
                
                {% if files_by_type.images %}
                <h3 style="font-size: 1.2rem; margin: 1.5rem 0 1rem 0; color: #2d3748;">الصور</h3>
                <div class="files-grid">
                    {% for file in files_by_type.images %}
                    <div class="file-item">
                        <div class="file-icon">🖼️</div>
                        <div class="file-name">{{ file.display_name or file.filename }}</div>
                        <div class="file-actions">
                            <a href="{{ url_for('view_file', event_id=event_id, filename=file.filename) }}" 
                               target="_blank" class="file-btn view-btn">عرض</a>
                            <a href="{{ url_for('download_file', event_id=event_id, filename=file.filename) }}" 
                               class="file-btn download-btn">تحميل</a>
                        </div>
                    </div>
                    {% endfor %}
                </div>
                {% endif %}
                
                {% if files_by_type.documents %}
                <h3 style="font-size: 1.2rem; margin: 1.5rem 0 1rem 0; color: #2d3748;">المستندات</h3>
                <div class="files-grid">
                    {% for file in files_by_type.documents %}
                    <div class="file-item">
                        <div class="file-icon">📄</div>
                        <div class="file-name">{{ file.display_name or file.filename }}</div>
                        <div class="file-actions">
                            <a href="{{ url_for('view_file', event_id=event_id, filename=file.filename) }}" 
                               target="_blank" class="file-btn view-btn">عرض</a>
                            <a href="{{ url_for('download_file', event_id=event_id, filename=file.filename) }}" 
                               class="file-btn download-btn">تحميل</a>
                        </div>
                    </div>
                    {% endfor %}
                </div>
                {% endif %}
                
                {% if files_by_type.other %}
                <h3 style="font-size: 1.2rem; margin: 1.5rem 0 1rem 0; color: #2d3748;">ملفات أخرى</h3>
                <div class="files-grid">
                    {% for file in files_by_type.other %}
                    <div class="file-item">
                        <div class="file-icon">📎</div>
                        <div class="file-name">{{ file.display_name or file.filename }}</div>
                        <div class="file-actions">
                            <a href="{{ url_for('view_file', event_id=event_id, filename=file.filename) }}" 
                               target="_blank" class="file-btn view-btn">عرض</a>
                            <a href="{{ url_for('download_file', event_id=event_id, filename=file.filename) }}" 
                               class="file-btn download-btn">تحميل</a>
                        </div>
                    </div>
                    {% endfor %}
                </div>
                {% endif %}
            </div>
            {% endif %}
        </div>
    </div>
    
    <script>
        function toggleTask(taskIndex, element) {
            {% if can_edit %}
            const completed = !element.classList.contains('completed');
            
            fetch(`/api/events/{{ event_id }}/tasks`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRF-Token': '{{ csrf_token() }}'   

                },
                body: JSON.stringify({
                    task_index: taskIndex,
                    completed: completed,
                    csrf_token: '{{ csrf_token() }}'

                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    element.classList.toggle('completed');
                    element.innerHTML = completed ? '✓' : '';
                    
                    const taskItem = element.parentElement;
                    const taskName = taskItem.querySelector('.task-name');
                    if (completed) {
                        taskName.style.textDecoration = 'line-through';
                        taskName.style.opacity = '0.6';
                    } else {
                        taskName.style.textDecoration = 'none';
                        taskName.style.opacity = '1';
                    }
                    
                    // Update progress
                    const progressFill = document.querySelector('.progress-fill');
                    const progressText = document.querySelector('.progress-text');
                    const progress = (data.completed_tasks / data.total_tasks) * 100;
                    
                    progressFill.style.width = progress + '%';
                    progressText.textContent = `${data.completed_tasks} من ${data.total_tasks} مهام مكتملة (${progress.toFixed(1)}%)`;
                }
            })
            .catch(error => {
                console.error('Error updating task:', error);
                alert('حدث خطأ أثناء تحديث المهمة');
            });
            {% endif %}
        }
    </script>
</body>
</html>
"""