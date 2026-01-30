"""
Supabase Database Schema Design (Refined with Role Separation)

This file contains the SQL commands to set up the database schema 
in Supabase for the 'Professor Luis Maia' platform.

You can run these SQL commands in the Supabase SQL Editor.

-- 1. Enable UUID extension
create extension if not exists "uuid-ossp";

-- 2. Define Custom Enums
create type public.class_status as enum (
  'pending',
  'confirmed',
  'rejected',
  'cancelled',
  'completed'
);

create type public.user_role as enum (
  'admin',
  'teacher',
  'student',
  'responsible'
);

create type public.student_grade_level as enum (
  'unspecified',
  '1st_grade',
  '2nd_grade',
  '3rd_grade',
  '4th_grade',
  '5th_grade',
  '6th_grade',
  '7th_grade',
  '8th_grade',
  '9th_grade',
  '1st_year_high',
  '2nd_year_high',
  '3rd_year_high'
);

-- 3. PROFILES Table (Central Identity)
-- Automatically linked to auth.users
create table public.profiles (
  id uuid references auth.users on delete cascade primary key,
  email text unique not null,
  full_name text not null,
  avatar_url text,
  role public.user_role default 'student'::public.user_role,
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

-- RLS for Profiles
alter table public.profiles enable row level security;
create policy "Public profiles are viewable by everyone" 
  on public.profiles for select using (true);
create policy "Users can update own profile" 
  on public.profiles for update using (auth.uid() = id);


-- 4. ROLE-SPECIFIC TABLES (Extensions of Profiles)

-- TABLE: RESPONSIBLES
-- Stores data specific to guardians/parents
create table public.responsibles (
  id uuid references public.profiles(id) on delete cascade primary key,
  whatsapp_number text not null, -- Contact specific to responsible
  stripe_customer_id text,       -- For payments
  created_at timestamptz default now()
);

alter table public.responsibles enable row level security;
create policy "Responsibles view own data" 
  on public.responsibles for select using (auth.uid() = id);


-- TABLE: TEACHERS
-- Stores data specific to teachers
create table public.teachers (
  id uuid references public.profiles(id) on delete cascade primary key,
  bio text,
  subjects text[], -- Array of subjects they can teach e.g., ['Math', 'Physics']
  available_hours jsonb, -- Flexible JSON structure for availability
  created_at timestamptz default now()
);

alter table public.teachers enable row level security;
create policy "Public view teachers" 
  on public.teachers for select using (true);
create policy "Teachers update own data" 
  on public.teachers for update using (auth.uid() = id);


-- TABLE: STUDENTS
-- Stores student specific info
create table public.students (
  id uuid references public.profiles(id) on delete cascade primary key,
  grade_level public.student_grade_level default 'unspecified'::public.student_grade_level,
  school_name text,
  
  -- Link to a responsible (Optional implementation: 
  -- 1. If students have their own login, they are in auth.users + profiles.
  -- 2. They can be linked to a responsible's profile.)
  responsible_id uuid references public.responsibles(id),
  
  created_at timestamptz default now()
);

alter table public.students enable row level security;
create policy "Students view own data" 
  on public.students for select using (auth.uid() = id);
create policy "Responsibles view their students" 
  on public.students for select using (
    exists (select 1 from public.responsibles where id = auth.uid() and id = students.responsible_id)
  );


-- 5. CLASSES / LESSONS TABLE
-- Now strictly links to specific roles
create table public.classes (
  id uuid default uuid_generate_v4() primary key,
  
  -- Participants
  student_id uuid references public.students(id) not null,
  teacher_id uuid references public.teachers(id), -- Nullable initially if selecting a pool, but ideal to be set
  
  -- Class Details
  subject text not null, 
  topic text,
  
  -- Scheduling
  date date not null,
  start_time time not null,
  end_time time not null,
  timezone text default 'America/Sao_Paulo',
  
  -- Status
  status public.class_status default 'pending'::public.class_status,
  
  -- Metadata
  notes text,
  meeting_link text,
  
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

-- Indexes
create index idx_classes_student_id on public.classes(student_id);
create index idx_classes_teacher_id on public.classes(teacher_id);
create index idx_classes_date on public.classes(date);

-- RLS: 
alter table public.classes enable row level security;

-- Users can view classes if they are the student OR the teacher
create policy "Users view own classes" 
  on public.classes for select
  using ( 
    auth.uid() = student_id 
    or auth.uid() = teacher_id
    -- Responsible viewing check:
    or exists (
      select 1 from public.students 
      where students.id = classes.student_id 
      and students.responsible_id = auth.uid()
    )
  );

-- Utility Trigger for updated_at
create or replace function public.handle_updated_at() 
returns trigger as $$
begin
  new.updated_at = now();
  return new;
end;
$$ language plpgsql;

create trigger on_profiles_updated before update on public.profiles
  for each row execute procedure public.handle_updated_at();

create trigger on_classes_updated before update on public.classes
  for each row execute procedure public.handle_updated_at();
"""
