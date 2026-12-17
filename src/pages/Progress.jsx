import React, { useState, useEffect, useMemo, useCallback } from 'react';
import { useSearchParams } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import '../css/main.css';
import '../css/progress.css';

// Class Configurations & Metadata
const CLASSES_DATA = [
  {
    key: 'class1',
    number: 1,
    name: 'Class 1',
    grade: '1st Grade',
    icon: 'fa-book-reader',
    totalStudents: 27,
    incharge: 'Mrs. Renu',
    description: 'Foundational literacy, mathematics, creative activities, and environmental awareness.',
    majorTestPdf: '/pdf/major_test/october/Oct_Class_1st_Report_Cards_8perPage.pdf',
    septemberMajorTestPdf: '/pdf/major_test/Class_1St_Report_Card.pdf',
    majorTestPdfName: 'Class 1st October Major Test Report Card'
  },
  {
    key: 'class2',
    number: 2,
    name: 'Class 2',
    grade: '2nd Grade',
    icon: 'fa-pencil-alt',
    totalStudents: 14,
    incharge: 'Mr. Kanhaiya Lal',
    description: 'Primary language comprehension, numeracy skills, general science, and arts.',
    majorTestPdf: '/pdf/major_test/october/Oct_Class_2nd_Report_Cards_8perPage.pdf',
    septemberMajorTestPdf: '/pdf/major_test/Class_2nd_Report_Card.pdf',
    majorTestPdfName: 'Class 2nd October Major Test Report Card'
  },
  {
    key: 'class3',
    number: 3,
    name: 'Class 3',
    grade: '3rd Grade',
    icon: 'fa-award',
    totalStudents: 23,
    incharge: 'Mr. Kanhaiya Lal',
    description: 'Intermediate primary curriculum, structured science & social studies, mathematics.',
    majorTestPdf: '/pdf/major_test/october/Oct_Class_3rd_Report_Cards_8perPage.pdf',
    septemberMajorTestPdf: '/pdf/major_test/Class_3Rd_Report_Card.pdf',
    majorTestPdfName: 'Class 3rd October Major Test Report Card'
  },
  {
    key: 'class4',
    number: 4,
    name: 'Class 4',
    grade: '4th Grade',
    icon: 'fa-graduation-cap',
    totalStudents: 23,
    incharge: 'Mr. Chandan Singh',
    description: 'Advanced primary learning, problem solving, English grammar, and environmental science.',
    majorTestPdf: '/pdf/major_test/october/Oct_Class_4th_5th_Report_Cards_8perPage.pdf',
    septemberMajorTestPdf: '/pdf/major_test/Class_4th_5th_Report_Cards.pdf',
    majorTestPdfName: 'Class 4th & 5th October Major Test Report Card'
  },
  {
    key: 'class5',
    number: 5,
    name: 'Class 5',
    grade: '5th Grade',
    icon: 'fa-user-graduate',
    totalStudents: 4,
    incharge: 'Mr. Chandan Singh',
    description: 'Senior primary board preparation, leadership, comprehensive assessment, and sports.',
    majorTestPdf: '/pdf/major_test/october/Oct_Class_4th_5th_Report_Cards_8perPage.pdf',
    septemberMajorTestPdf: '/pdf/major_test/Class_4th_5th_Report_Cards.pdf',
    majorTestPdfName: 'Class 4th & 5th October Major Test Report Card'
  },
];

const UKG_PDFS = {
  reportCards: '/pdf/major_test/october/Oct_UKG_Report_Cards_8perPage.pdf',
  simpleList: '/pdf/major_test/october/Oct_UKG_Simple_List.pdf',
};

// Marking Schemes matching official Class 1–5 school structure
const MAIN_SCHEME_1_2 = {
  test1Max: 10,
  test2Max: 10,
  test3Max: 10,
  totalTestMax: 30,
  hyWrittenMax: 35,
  hyOralMax: 35,
  hyTotalMax: 70,
  yrWrittenMax: 50,
  yrOralMax: 50,
  yrTotalMax: 100,
  totalMax: 200
};

const MAIN_SCHEME_3_5 = {
  test1Max: 10,
  test2Max: 10,
  test3Max: 10,
  totalTestMax: 30,
  hyWrittenMax: 50,
  hyOralMax: 20,
  hyTotalMax: 70,
  yrWrittenMax: 80,
  yrOralMax: 20,
  yrTotalMax: 100,
  totalMax: 200
};

const CO_SCHOLASTIC_SCHEME = {
  test1Max: 5,
  test2Max: 5,
  test3Max: 5,
  totalTestMax: 15,
  hyWrittenMax: 15,
  hyOralMax: 20,
  hyTotalMax: 35,
  yrWrittenMax: 20,
  yrOralMax: 30,
  yrTotalMax: 50,
  totalMax: 100
};

const SUBJECT_LABELS = {
  mathematics: 'Mathematics',
  maths: 'Mathematics',
  hindi: 'Hindi',
  english: 'English',
  evs: 'EVS'
};

function formatSubjectTitle(key) {
  const lower = String(key || '').toLowerCase();
  if (SUBJECT_LABELS[lower]) return SUBJECT_LABELS[lower];
  return lower.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase());
}

function renderSubjectIcon(name) {
  const lower = String(name || '').toLowerCase();
  if (lower === 'mathematics') {
    return <span className="sub-icon-badge math-bg">+-<br/>*x</span>;
  }
  if (lower === 'hindi') {
    return <span className="sub-icon-badge hindi-bg">अ</span>;
  }
  if (lower === 'english') {
    return <span className="sub-icon-badge eng-bg">Eng</span>;
  }
  if (lower === 'evs') {
    return <span className="sub-icon-badge evs-bg">🌿</span>;
  }
  return <span className="sub-icon-badge eng-bg">{String(name || 'S').slice(0, 3)}</span>;
}

// Helper to parse numeric values safely
function parseMark(val) {
  if (val === null || val === undefined || val === '' || val === '—' || val === '-') return null;
  const num = Number(val);
  return isNaN(num) ? null : num;
}

// Resolve subjects & marking scheme dynamically per class
function getClassSubjects(classNumber, classExamData, examConfig) {
  const classKey = `class${classNumber}`;
  const mainScheme = Number(classNumber) <= 2 ? MAIN_SCHEME_1_2 : MAIN_SCHEME_3_5;
  const cfgClass = examConfig?.classes?.[classKey];

  let mainKeys = Array.isArray(cfgClass?.main_subjects) && cfgClass.main_subjects.length > 0
    ? cfgClass.main_subjects.map(s => s.toLowerCase())
    : (Number(classNumber) === 1 ? ['mathematics', 'hindi', 'english'] : ['mathematics', 'hindi', 'english', 'evs']);

  // Keep consistent display order: Mathematics, Hindi, English, EVS
  const preferredOrder = ['mathematics', 'hindi', 'english', 'evs'];
  mainKeys = [
    ...preferredOrder.filter(k => mainKeys.includes(k)),
    ...mainKeys.filter(k => !preferredOrder.includes(k))
  ];

  // Auto-include EVS for Class 1 if any exam/test data contains non-null EVS marks
  if (Number(classNumber) === 1 && !mainKeys.includes('evs') && classExamData) {
    const lists = [classExamData.test1, classExamData.test2, classExamData.test3, classExamData.halfYearly, classExamData.yearly];
    const hasEvsData = lists.some(list =>
      Array.isArray(list) && list.some(item =>
        parseMark(item?.evs ?? item?.evs_written ?? item?.evs_oral) !== null
      )
    );
    if (hasEvsData) {
      mainKeys.push('evs');
    }
  }

  const coKeys = Array.isArray(cfgClass?.co_scholastic_subjects)
    ? cfgClass.co_scholastic_subjects.map(s => s.toLowerCase()).filter(k => !mainKeys.includes(k))
    : [];

  return [
    ...mainKeys.map(key => ({ key, name: formatSubjectTitle(key), isCoScholastic: false, ...mainScheme })),
    ...coKeys.map(key => ({ key, name: formatSubjectTitle(key), isCoScholastic: true, ...CO_SCHOLASTIC_SCHEME }))
  ];
}

function hasAnySubjectMarkInList(list, subjectsList) {
  if (!Array.isArray(list) || list.length === 0) return false;
  return list.some(item =>
    subjectsList.some(sub => {
      const k = sub.key;
      const alt = k === 'mathematics' ? 'maths' : k;
      return (
        parseMark(item?.[`${k}_written`] ?? item?.[`${alt}_written`] ?? item?.[k]?.written ?? item?.[alt]?.written ?? item?.[k] ?? item?.[alt]) !== null ||
        parseMark(item?.[`${k}_oral`] ?? item?.[`${alt}_oral`] ?? item?.[k]?.oral ?? item?.[alt]?.oral) !== null
      );
    })
  );
}

// Compute real marks for a student dynamically based on loaded exam files
function computeStudentMarks(student, classExamData, allClassStudents = [], examConfig = null) {
  if (!student) return null;
  const roll = student.rollNo;
  const subjectsList = getClassSubjects(student.classNumber, classExamData, examConfig);

  const normalizeName = (s) => {
    if (!s) return '';
    return s.toLowerCase().replace(/[^a-z0-9]/g, '');
  };

  const stuNormName = normalizeName(student.name);

  const findRecord = (list) => {
    if (!Array.isArray(list) || list.length === 0) return null;
    // 1. Primary match by student name
    if (stuNormName) {
      const nameMatch = list.find(item => {
        const itemNorm = normalizeName(item.student_name || item.name || '');
        return itemNorm && (itemNorm === stuNormName || itemNorm.includes(stuNormName) || stuNormName.includes(itemNorm));
      });
      if (nameMatch) return nameMatch;
    }
    // 2. Fallback to roll number or ID
    return list.find(item => {
      const itemRoll = String(item.roll_no ?? item.roll ?? '').replace(/\D/g, '');
      return itemRoll === String(roll) || item.student_id === student.id;
    }) || null;
  };

  const t1Data = findRecord(classExamData?.test1);
  const t2Data = findRecord(classExamData?.test2);
  const t3Data = findRecord(classExamData?.test3);
  const hyData = findRecord(classExamData?.halfYearly);
  const yrData = findRecord(classExamData?.yearly);

  const hasClassT1 = hasAnySubjectMarkInList(classExamData?.test1, subjectsList);
  const hasClassT2 = hasAnySubjectMarkInList(classExamData?.test2, subjectsList);
  const hasClassT3 = hasAnySubjectMarkInList(classExamData?.test3, subjectsList);
  const hasClassHY = hasAnySubjectMarkInList(classExamData?.halfYearly, subjectsList);
  const hasClassYR = hasAnySubjectMarkInList(classExamData?.yearly, subjectsList);

  let anyMarkPresent = false;
  let grandObtained = 0;
  let conductedMax = 0;
  let totalTestsSum = 0;
  let totalTestsMax = 0;
  let totalHySum = 0;
  let totalHyMax = 0;
  let totalYrSum = 0;
  let totalYrMax = 0;

  const subjectsData = subjectsList.map((sub) => {
    const key = sub.key;
    const mathsKey = key === 'mathematics' ? 'maths' : key;

    // 3 Periodic Tests (10 Marks each for main, 5 each for co-scholastic)
    const t1 = parseMark(t1Data?.[`${key}_written`] ?? t1Data?.[`${mathsKey}_written`] ?? t1Data?.[key] ?? t1Data?.[mathsKey]);
    const t2 = parseMark(t2Data?.[`${key}_written`] ?? t2Data?.[`${mathsKey}_written`] ?? t2Data?.[key] ?? t2Data?.[mathsKey]);
    const t3 = parseMark(t3Data?.[`${key}_written`] ?? t3Data?.[`${mathsKey}_written`] ?? t3Data?.[key] ?? t3Data?.[mathsKey]);
    let totalT = null;
    if (t1 !== null || t2 !== null || t3 !== null) {
      totalT = (t1 || 0) + (t2 || 0) + (t3 || 0);
      anyMarkPresent = true;
      totalTestsSum += totalT;
    }
    totalTestsMax += sub.totalTestMax;
    if (hasClassT1) conductedMax += sub.test1Max;
    if (hasClassT2) conductedMax += sub.test2Max;
    if (hasClassT3) conductedMax += sub.test3Max;

    // Half Yearly (Written & Oral)
    const hyW = parseMark(hyData?.[`${key}_written`] ?? hyData?.[`${mathsKey}_written`] ?? hyData?.[key]?.written ?? hyData?.[mathsKey]?.written ?? hyData?.[key]);
    const hyO = sub.hyOralMax !== null
      ? parseMark(hyData?.[`${key}_oral`] ?? hyData?.[`${mathsKey}_oral`] ?? hyData?.[key]?.oral ?? hyData?.[mathsKey]?.oral)
      : null;
    let hyT = null;
    if (hyW !== null || hyO !== null) {
      hyT = (hyW || 0) + (hyO || 0);
      anyMarkPresent = true;
      totalHySum += hyT;
    }
    totalHyMax += sub.hyTotalMax;
    if (hasClassHY) conductedMax += sub.hyTotalMax;

    // Yearly (Written & Oral)
    const yrW = parseMark(yrData?.[`${key}_written`] ?? yrData?.[`${mathsKey}_written`] ?? yrData?.[key]?.written ?? yrData?.[mathsKey]?.written ?? yrData?.[key]);
    const yrO = sub.yrOralMax !== null
      ? parseMark(yrData?.[`${key}_oral`] ?? yrData?.[`${mathsKey}_oral`] ?? yrData?.[key]?.oral ?? yrData?.[mathsKey]?.oral)
      : null;
    let yrT = null;
    if (yrW !== null || yrO !== null) {
      yrT = (yrW || 0) + (yrO || 0);
      anyMarkPresent = true;
      totalYrSum += yrT;
    }
    totalYrMax += sub.yrTotalMax;
    if (hasClassYR) conductedMax += sub.yrTotalMax;

    // Subject Grand Total = Tests + Half Yearly + Yearly
    let subTotal = null;
    if (hyT !== null || yrT !== null) {
      subTotal = (totalT || 0) + (hyT || 0) + (yrT || 0);
      grandObtained += subTotal;
    } else if (totalT !== null) {
      grandObtained += totalT;
    }

    return {
      name: sub.name,
      isCoScholastic: sub.isCoScholastic,
      test1: t1,
      test1Max: sub.test1Max,
      test2: t2,
      test2Max: sub.test2Max,
      test3: t3,
      test3Max: sub.test3Max,
      totalTest: totalT,
      totalTestMax: sub.totalTestMax,
      hyWritten: hyW,
      hyWrittenMax: sub.hyWrittenMax,
      hyOral: hyO,
      hyOralMax: sub.hyOralMax,
      hyTotal: hyT,
      hyTotalMax: sub.hyTotalMax,
      yrWritten: yrW,
      yrWrittenMax: sub.yrWrittenMax,
      yrOral: yrO,
      yrOralMax: sub.yrOralMax,
      yrTotal: yrT,
      yrTotalMax: sub.yrTotalMax,
      subTotal,
      totalMax: sub.totalMax
    };
  });

  const hasExams = hasClassHY || hasClassYR;
  const maxMarks = subjectsData.reduce((acc, s) => acc + s.totalMax, 0);
  const totalObtained = hasExams ? grandObtained : null;
  const totalConductedMax = hasExams ? conductedMax : 0;

  // Percentage is not calculated for periodic tests alone (only once Half Yearly or Yearly is conducted)
  const percentage = hasExams && totalConductedMax > 0 && totalObtained !== null
    ? parseFloat(((totalObtained / totalConductedMax) * 100).toFixed(2))
    : null;

  let grade = null;
  let remark = null;
  if (percentage !== null) {
    if (percentage >= 90) { grade = 'A+'; remark = 'Outstanding academic performance with exemplary subject mastery.'; }
    else if (percentage >= 75) { grade = 'A'; remark = 'Excellent conceptual clarity and commendable participation in class.'; }
    else if (percentage >= 60) { grade = 'B'; remark = 'Very good academic progress with steady improvement across subjects.'; }
    else if (percentage >= 45) { grade = 'C'; remark = 'Good effort. Continued regular practice is recommended.'; }
    else if (percentage >= 33) { grade = 'D'; remark = 'Satisfactory. Needs focused guidance and consistent daily revision.'; }
    else { grade = 'F'; remark = 'Needs intensive remedial support and extra guidance.'; }
  }

  // Calculate Rank among students who have marks in this class
  let displayRank = student.rank || '—';
  if (hasExams && allClassStudents.length > 0 && totalObtained !== null) {
    const studentsWithMarks = allClassStudents
      .map(s => computeStudentMarks(s, classExamData, [], examConfig))
      .filter(res => res && res.hasExams && res.totalObtained !== null)
      .sort((a, b) => (b.totalObtained || 0) - (a.totalObtained || 0));

    const rankIdx = studentsWithMarks.findIndex(r => r.totalObtained === totalObtained);
    if (rankIdx !== -1) {
      const rNum = rankIdx + 1;
      const suffix = rNum === 1 ? 'st' : rNum === 2 ? 'nd' : rNum === 3 ? 'rd' : 'th';
      displayRank = `${rNum}${suffix}`;
    }
  }

  return {
    hasMarks: anyMarkPresent,
    hasExams,
    hasClassHY,
    hasClassYR,
    subjectsData,
    totalTestsSum: anyMarkPresent ? totalTestsSum : null,
    totalTestsMax,
    totalHySum: hasClassHY ? totalHySum : null,
    totalHyMax,
    totalYrSum: hasClassYR ? totalYrSum : null,
    totalYrMax,
    totalObtained,
    totalConductedMax,
    maxMarks,
    percentage,
    grade,
    remark,
    displayRank,
    attendance: student?.attendance || '—'
  };
}

export default function Progress() {
  // Navigation State driven by URL Search Params for seamless browser back/forward navigation
  const [searchParams, setSearchParams] = useSearchParams();
  const classParam = searchParams.get('class');
  const studentParam = searchParams.get('student');

  // Data & Filter State
  const [allStudents, setAllStudents] = useState([]);
  const [classExamData, setClassExamData] = useState({});
  const [examConfig, setExamConfig] = useState(null);
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState('');
  const [sortBy, setSortBy] = useState('roll-asc');
  const [showDownloadNotice, setShowDownloadNotice] = useState(false);
  const [exportingPdf, setExportingPdf] = useState(false);

  // Normalize & validate ?class=... query param against supported classes
  const validClassKey = useMemo(() => {
    if (!classParam) return null;
    const raw = classParam.trim();
    const direct = CLASSES_DATA.find(c => c.key.toLowerCase() === raw.toLowerCase());
    if (direct) return direct.key;
    const numMatch = raw.match(/^(?:class[-_\s]*)?([1-5])(?:st|nd|rd|th)?$/i);
    if (numMatch) {
      const byNum = CLASSES_DATA.find(c => String(c.number) === numMatch[1]);
      if (byNum) return byNum.key;
    }
    return null;
  }, [classParam]);

  const selectedStudent = useMemo(() => {
    if (!studentParam || allStudents.length === 0) return null;
    const target = studentParam.trim();
    const targetLower = target.toLowerCase();

    // 1. Exact ID match inside the requested class (or across all classes if class is missing/invalid)
    const idMatches = allStudents.filter(s => s.id.toLowerCase() === targetLower);
    if (idMatches.length > 0) {
      return (validClassKey && idMatches.find(s => s.classKey === validClassKey)) || idMatches[0];
    }

    // 2. Roll-number fallback scoped strictly to the requested class
    if (validClassKey && /^\d+$/.test(target)) {
      const rollNum = Number(target);
      return allStudents.find(s => s.classKey === validClassKey && s.rollNo === rollNum) || null;
    }

    return null;
  }, [studentParam, allStudents, validClassKey]);

  const selectedClassKey = selectedStudent?.classKey || validClassKey || null;

  // Redirect gracefully when URL has unknown class, missing/changed student, or non-canonical params
  useEffect(() => {
    if (loading) return;

    if (classParam && !validClassKey && !selectedStudent) {
      setSearchParams({}, { replace: true });
      return;
    }

    if (allStudents.length > 0 && studentParam && !selectedStudent) {
      if (validClassKey) {
        setSearchParams({ class: validClassKey }, { replace: true });
      } else {
        setSearchParams({}, { replace: true });
      }
      return;
    }

    if (selectedStudent && (classParam !== selectedStudent.classKey || studentParam !== selectedStudent.id)) {
      setSearchParams({ class: selectedStudent.classKey, student: selectedStudent.id }, { replace: true });
      return;
    }

    if (validClassKey && !studentParam && classParam !== validClassKey) {
      setSearchParams({ class: validClassKey }, { replace: true });
    }
  }, [loading, allStudents.length, classParam, validClassKey, studentParam, selectedStudent, setSearchParams]);

  const currentStep = useMemo(() => {
    if (studentParam && selectedStudent) return 'marksheet';
    if (selectedClassKey) return 'students';
    return 'classes';
  }, [studentParam, selectedStudent, selectedClassKey]);

  // Load student lists & exam results dynamically from JSON files
  useEffect(() => {
    async function fetchStudents() {
      setLoading(true);
      try {
        const classNums = [1, 2, 3, 4, 5];
        const examMap = {};

        const configPromise = fetch(`/json/exam_config.json?v=${Date.now()}`)
          .then(res => (res.ok ? res.json() : null))
          .catch(() => null);

        const promises = classNums.map(async (num) => {
          const cKey = `class${num}`;
          const [studentsRes, attRes, t1Res, t2Res, t3Res, hyRes, yrRes] = await Promise.all([
            fetch(`/json/class${num}/class${num}_students.json?v=${Date.now()}`).then(res => (res.ok ? res.json() : [])).catch(() => []),
            fetch(`/json/class${num}/attendance.json?v=${Date.now()}`).then(res => (res.ok ? res.json() : [])).catch(() => []),
            fetch(`/json/class${num}/test1.json?v=${Date.now()}`).then(res => (res.ok ? res.json() : [])).catch(() => []),
            fetch(`/json/class${num}/test2.json?v=${Date.now()}`).then(res => (res.ok ? res.json() : [])).catch(() => []),
            fetch(`/json/class${num}/test3.json?v=${Date.now()}`).then(res => (res.ok ? res.json() : [])).catch(() => []),
            fetch(`/json/class${num}/half_yearly.json?v=${Date.now()}`).then(res => (res.ok ? res.json() : [])).catch(() => []),
            fetch(`/json/class${num}/yearly.json?v=${Date.now()}`).then(res => (res.ok ? res.json() : [])).catch(() => [])
          ]);

          examMap[cKey] = {
            attendance: attRes || [],
            test1: t1Res || [],
            test2: t2Res || [],
            test3: t3Res || [],
            halfYearly: hyRes || [],
            yearly: yrRes || []
          };

          const attMap = {};
          (attRes || []).forEach(item => {
            const r = String(item.roll_no ?? item.roll ?? '').replace(/\D/g, '');
            if (r) {
              attMap[r] = item.attendance || (item.present_days ? `${item.present_days} / ${item.total_days || 200} Days` : '');
            }
          });

          return (studentsRes || []).map(item => {
            const roll = Number(item.roll_no) || 1;
            const formattedRoll = String(roll).padStart(2, '0');
            const imagePath = item.image.startsWith('/') ? item.image : `/images/students/${item.image}`;
            const attVal = attMap[String(roll)] || item.attendance || '—';
            return {
              id: `STU${num}_${formattedRoll}`,
              rollNo: roll,
              rollFormatted: formattedRoll,
              name: item.student_name || 'Student',
              classKey: cKey,
              className: `Class ${num}`,
              classNumber: num,
              image: imagePath,
              fatherName: item.father_name || '',
              motherName: item.mother_name || '',
              dob: item.dob || '',
              attendance: attVal,
              session: '2026-27'
            };
          });
        });

        const [configData, ...results] = await Promise.all([configPromise, ...promises]);
        setExamConfig(configData);
        setAllStudents(results.flat());
        setClassExamData(examMap);
      } catch (error) {
        console.error('Failed to load student data:', error);
      } finally {
        setLoading(false);
      }
    }

    fetchStudents();
  }, []);

  // Current selected class object
  const currentClassObj = useMemo(() => {
    return CLASSES_DATA.find(c => c.key === selectedClassKey) || null;
  }, [selectedClassKey]);

  // Students in currently selected class
  const classStudentsList = useMemo(() => {
    if (!selectedClassKey) return [];
    return allStudents.filter(s => s.classKey === selectedClassKey);
  }, [allStudents, selectedClassKey]);

  // Filtered & Sorted Class Students
  const filteredClassStudents = useMemo(() => {
    return classStudentsList
      .filter(stu => {
        const q = searchQuery.toLowerCase().trim();
        return (
          !q ||
          stu.name.toLowerCase().includes(q) ||
          stu.rollNo.toString().includes(q)
        );
      })
      .sort((a, b) => {
        if (sortBy === 'roll-asc') return a.rollNo - b.rollNo;
        if (sortBy === 'roll-desc') return b.rollNo - a.rollNo;
        if (sortBy === 'name-asc') return a.name.localeCompare(b.name);
        if (sortBy === 'name-desc') return b.name.localeCompare(a.name);
        return 0;
      });
  }, [classStudentsList, searchQuery, sortBy]);

  // Handle Selecting a Class
  const handleSelectClass = (classKey) => {
    setSearchQuery('');
    setSearchParams({ class: classKey });
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  // Handle Selecting a Student
  const handleSelectStudent = (student) => {
    setSearchParams({ class: student.classKey, student: student.id });
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  // Navigation handlers inside Marksheet view
  const handleNextStudent = useCallback(() => {
    if (!selectedStudent || filteredClassStudents.length === 0) return;
    const currentIndex = filteredClassStudents.findIndex(s => s.id === selectedStudent.id);
    const nextIndex = (currentIndex + 1) % filteredClassStudents.length;
    const nextStu = filteredClassStudents[nextIndex];
    setSearchParams({ class: nextStu.classKey, student: nextStu.id });
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }, [selectedStudent, filteredClassStudents, setSearchParams]);

  const handlePrevStudent = useCallback(() => {
    if (!selectedStudent || filteredClassStudents.length === 0) return;
    const currentIndex = filteredClassStudents.findIndex(s => s.id === selectedStudent.id);
    const prevIndex = (currentIndex - 1 + filteredClassStudents.length) % filteredClassStudents.length;
    const prevStu = filteredClassStudents[prevIndex];
    setSearchParams({ class: prevStu.classKey, student: prevStu.id });
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }, [selectedStudent, filteredClassStudents, setSearchParams]);

  // Keyboard navigation
  useEffect(() => {
    function handleKeyDown(e) {
      if (currentStep !== 'marksheet') return;
      if (e.key === 'ArrowRight') handleNextStudent();
      if (e.key === 'ArrowLeft') handlePrevStudent();
      if (e.key === 'Escape') {
        if (showDownloadNotice) setShowDownloadNotice(false);
        else if (selectedClassKey) setSearchParams({ class: selectedClassKey });
        else setSearchParams({});
      }
    }
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [currentStep, handleNextStudent, handlePrevStudent, showDownloadNotice, selectedClassKey, setSearchParams]);

  // Dynamically set PDF file name format: class_x-student_name on Save / Print
  useEffect(() => {
    if (currentStep === 'marksheet' && selectedStudent) {
      const classNum = selectedStudent.classNumber || (selectedClassKey ? selectedClassKey.replace(/\D/g, '') : '1');
      const safeStudentName = (selectedStudent.name || 'student')
        .trim()
        .toLowerCase()
        .replace(/\s+/g, '_')
        .replace(/[^a-z0-9_-]/g, '');

      const targetTitle = `class_${classNum}-${safeStudentName}`;
      const originalTitle = document.title;

      const handleBeforePrint = () => {
        document.title = targetTitle;
      };

      const handleAfterPrint = () => {
        document.title = originalTitle;
      };

      window.addEventListener('beforeprint', handleBeforePrint);
      window.addEventListener('afterprint', handleAfterPrint);

      return () => {
        window.removeEventListener('beforeprint', handleBeforePrint);
        window.removeEventListener('afterprint', handleAfterPrint);
      };
    }
  }, [currentStep, selectedStudent, selectedClassKey]);

  // Print Action
  const handlePrint = () => {
    if (selectedStudent) {
      const classNum = selectedStudent.classNumber || (selectedClassKey ? selectedClassKey.replace(/\D/g, '') : '1');
      const safeStudentName = (selectedStudent.name || 'student')
        .trim()
        .toLowerCase()
        .replace(/\s+/g, '_')
        .replace(/[^a-z0-9_-]/g, '');

      const targetTitle = `class_${classNum}-${safeStudentName}`;
      const prevTitle = document.title;
      document.title = targetTitle;

      window.print();

      setTimeout(() => {
        document.title = prevTitle;
      }, 1500);
    } else {
      window.print();
    }
  };

  // Direct 1-Page A4 Portrait PDF Download Action
  const handleDownloadPdf = async () => {
    const element = document.getElementById('printableMarksheet');
    if (!element || !selectedStudent) {
      handlePrint();
      return;
    }

    setExportingPdf(true);
    element.classList.add('pdf-export-a4');

    try {
      const mod = await import('html2pdf.js');
      const html2pdf = mod.default || mod;
      const classNum = selectedStudent.classNumber || (selectedClassKey ? selectedClassKey.replace(/\D/g, '') : '1');
      const safeStudentName = (selectedStudent.name || 'student')
        .trim()
        .toLowerCase()
        .replace(/\s+/g, '_')
        .replace(/[^a-z0-9_-]/g, '');

      const opt = {
        margin: [2, 2, 2, 2],
        filename: `class_${classNum}-${safeStudentName}_marksheet_A4.pdf`,
        image: { type: 'jpeg', quality: 0.98 },
        html2canvas: {
          scale: 3,
          useCORS: true,
          logging: false,
          scrollX: 0,
          scrollY: 0,
          windowWidth: 900
        },
        jsPDF: {
          unit: 'mm',
          format: 'a4',
          orientation: 'portrait'
        },
        pagebreak: { mode: ['avoid-all', 'css'] }
      };

      await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
      await html2pdf().set(opt).from(element).save();
    } catch (err) {
      console.error('Direct A4 PDF export failed, falling back to print dialog:', err);
      handlePrint();
    } finally {
      element.classList.remove('pdf-export-a4');
      setExportingPdf(false);
    }
  };

  return (
    <main>
      <section className="progress-portal-section">
        <div className="progress-container">
          
          {/* ========================================================================= */}
          {/* STEP 1: CLASS SELECTION SCREEN                                            */}
          {/* ========================================================================= */}
          {currentStep === 'classes' && (
            <motion.div
              key="classes-screen"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ duration: 0.4 }}
            >
              <div className="portal-hero">
                <div className="portal-badge">
                  <i className="fas fa-graduation-cap"></i>
                  <span>Academic Session 2026-27</span>
                  <span>•</span>
                  <span>Shree Jagdamba Convent School</span>
                </div>
                
                <h1 className="portal-title">
                  Select Your <span>Class</span>
                </h1>
                
                <p className="portal-subtitle">
                  Please select a class from the list below to view enrolled students, attendance records, and comprehensive academic progress reports.
                </p>
              </div>

              {loading ? (
                <div className="portal-empty-state">
                  <i className="fas fa-spinner fa-spin portal-empty-icon"></i>
                  <h3>Loading Academic Records...</h3>
                  <p>Fetching student archives for Session 2026-27.</p>
                </div>
              ) : (
                <div className="class-selection-grid">
                  {CLASSES_DATA.map((cls) => {
                    const studentCount = allStudents.filter(s => s.classKey === cls.key).length || cls.totalStudents;
                    return (
                      <motion.div
                        key={cls.key}
                        className="class-card-box"
                        whileHover={{ y: -8 }}
                        onClick={() => handleSelectClass(cls.key)}
                      >
                        <div>
                          <div className="class-card-header">
                            <div className="class-card-icon">
                              <i className={`fas ${cls.icon}`}></i>
                            </div>
                            <span className="class-card-pill">
                              {studentCount} Students
                            </span>
                          </div>

                          <h2 className="class-card-name">{cls.name}</h2>
                          <p className="class-card-desc">{cls.description}</p>

                          <div className="class-card-meta">
                            <div className="class-card-meta-row">
                              <span className="class-meta-label">Class Teacher:</span>
                              <span className="class-meta-val">{cls.incharge}</span>
                            </div>
                            <div className="class-card-meta-row">
                              <span className="class-meta-label">Session:</span>
                              <span className="class-meta-val">2026-27 Active</span>
                            </div>
                          </div>
                        </div>

                        <div className="class-card-actions-wrap">
                          <button
                            className="class-card-btn"
                            type="button"
                            onClick={(e) => {
                              e.stopPropagation();
                              handleSelectClass(cls.key);
                            }}
                          >
                            <span>Open {cls.name} Students</span>
                            <i className="fas fa-arrow-right"></i>
                          </button>
                        </div>
                      </motion.div>
                    );
                  })}
                </div>
              )}

              {/* Major Test Overview & UKG Download Card (Bottom) */}
              <div className="portal-test-overview-card">
                <div className="test-overview-info">
                  <div className="test-overview-badge">
                    <span className="live-pulse"></span>
                    <i className="fas fa-file-invoice"></i>
                    <span>MAJOR TEST REPORT CARDS • SESSION 2026-27</span>
                  </div>
                  <h2 className="test-overview-title">
                    Official October (Latest) & September Report Cards
                  </h2>
                  <p className="test-overview-desc">
                    Printable 8-per-page colored cards with student photos, subject marks, percentage, and ranks. Select a class above for class reports or download UKG PDFs here.
                  </p>
                </div>
                <div className="test-overview-ukg-actions">
                  <span className="ukg-label">UKG Class:</span>
                  <a
                    href={UKG_PDFS.reportCards}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="ukg-quick-btn cards"
                    title="Download UKG October Report Cards PDF"
                  >
                    <i className="fas fa-file-pdf"></i>
                    <span>UKG Report Cards (Oct)</span>
                  </a>
                  <a
                    href={UKG_PDFS.simpleList}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="ukg-quick-btn list"
                    title="Download UKG October Summary List PDF"
                  >
                    <i className="fas fa-list-ol"></i>
                    <span>UKG Summary List</span>
                  </a>
                </div>
              </div>
            </motion.div>
          )}

          {/* ========================================================================= */}
          {/* STEP 2: CLASS STUDENTS ROSTER SCREEN                                      */}
          {/* ========================================================================= */}
          {currentStep === 'students' && currentClassObj && (
            <motion.div
              key="students-screen"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ duration: 0.4 }}
            >
              {/* Top Navigation Bar */}
              <div className="portal-nav-top-bar">
                <button
                  className="portal-back-btn"
                  onClick={() => {
                    setSearchParams({});
                    window.scrollTo({ top: 0, behavior: 'smooth' });
                  }}
                  type="button"
                >
                  <i className="fas fa-arrow-left"></i>
                  <span>Back to Class Selection</span>
                </button>

                <div className="portal-top-bar-right">
                  {currentClassObj.majorTestPdf && (
                    <a
                      href={currentClassObj.majorTestPdf}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="portal-top-pdf-btn oct"
                      title={`Open ${currentClassObj.name} October Major Test Official PDF`}
                    >
                      <i className="fas fa-file-pdf"></i>
                      <span>Oct Test PDF</span>
                      <span className="pdf-tag-new">NEW</span>
                    </a>
                  )}
                  {currentClassObj.septemberMajorTestPdf && (
                    <a
                      href={currentClassObj.septemberMajorTestPdf}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="portal-top-pdf-btn sep"
                      title={`Open ${currentClassObj.name} September Major Test Official PDF`}
                    >
                      <i className="fas fa-file-pdf"></i>
                      <span>Sep Test PDF</span>
                    </a>
                  )}
                  <div className="portal-breadcrumb-tag">
                    <i className={`fas ${currentClassObj.icon}`}></i>
                    <span>{currentClassObj.name} ({classStudentsList.length} Students)</span>
                  </div>
                </div>
              </div>

              {/* Class Title Header */}
              <div className="portal-hero" style={{ marginBottom: '1.4rem' }}>
                <h1 className="portal-title">
                  {currentClassObj.name} <span>Student Roster</span>
                </h1>
                <p className="portal-subtitle">
                  Class Teacher: <strong>{currentClassObj.incharge}</strong> • Academic Session: <strong>2026-27</strong> • Select a student to open their detailed marksheet.
                </p>
              </div>

              {/* Major Test PDF Download/View Banner for Parents */}
              {(currentClassObj.majorTestPdf || currentClassObj.septemberMajorTestPdf) && (
                <div className="class-major-pdf-banner">
                  <div className="class-major-pdf-icon">
                    <i className="fas fa-file-pdf"></i>
                  </div>
                  <div className="class-major-pdf-info">
                    <div className="class-major-pdf-tag">
                      <span className="live-dot"></span>
                      <span>Session 2026-27 • Major Test Reports</span>
                    </div>
                    <h3 className="class-major-pdf-title">
                      {currentClassObj.name} Official Major Test PDF Reports
                    </h3>
                    <p className="class-major-pdf-desc">
                      Download 8-per-page printable colored cards with student photos, subject marks, percentage, and ranks for October & September tests.
                    </p>
                  </div>
                  <div className="class-major-pdf-actions-dual">
                    {currentClassObj.majorTestPdf && (
                      <div className="pdf-action-card oct">
                        <div className="pdf-card-label">
                          <span className="term-badge oct">OCTOBER (LATEST)</span>
                        </div>
                        <div className="pdf-card-btns">
                          <a
                            href={currentClassObj.majorTestPdf}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="action-btn primary"
                          >
                            <i className="fas fa-external-link-alt"></i>
                            <span>Open PDF</span>
                          </a>
                          <a
                            href={currentClassObj.majorTestPdf}
                            download={currentClassObj.majorTestPdf.split('/').pop()}
                            className="action-btn secondary"
                            title="Download October PDF"
                          >
                            <i className="fas fa-download"></i>
                          </a>
                        </div>
                      </div>
                    )}
                    {currentClassObj.septemberMajorTestPdf && (
                      <div className="pdf-action-card sep">
                        <div className="pdf-card-label">
                          <span className="term-badge sep">SEPTEMBER</span>
                        </div>
                        <div className="pdf-card-btns">
                          <a
                            href={currentClassObj.septemberMajorTestPdf}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="action-btn outline"
                          >
                            <i className="fas fa-external-link-alt"></i>
                            <span>Open PDF</span>
                          </a>
                          <a
                            href={currentClassObj.septemberMajorTestPdf}
                            download={currentClassObj.septemberMajorTestPdf.split('/').pop()}
                            className="action-btn secondary"
                            title="Download September PDF"
                          >
                            <i className="fas fa-download"></i>
                          </a>
                        </div>
                      </div>
                    )}
                  </div>
                </div>
              )}

              {/* Toolbar: Search, Sort & View Controls */}
              <div className="portal-toolbar">
                <div className="search-box-wrap">
                  <i className="fas fa-search search-icon"></i>
                  <input
                    type="text"
                    className="search-input"
                    placeholder={`Search ${currentClassObj.name} student by name or roll number...`}
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                  />
                  {searchQuery && (
                    <button
                      className="search-clear-btn"
                      onClick={() => setSearchQuery('')}
                      title="Clear search"
                    >
                      <i className="fas fa-times"></i>
                    </button>
                  )}
                </div>

                <div className="toolbar-actions">
                  <div className="sort-select-wrap">
                    <select
                      className="sort-select"
                      value={sortBy}
                      onChange={(e) => setSortBy(e.target.value)}
                    >
                      <option value="roll-asc">Roll No: Low to High</option>
                      <option value="roll-desc">Roll No: High to Low</option>
                      <option value="name-asc">Name: A to Z</option>
                      <option value="name-desc">Name: Z to A</option>
                    </select>
                    <i className="fas fa-chevron-down sort-select-icon"></i>
                  </div>
                </div>
              </div>

              {/* Students Content Area */}
              {filteredClassStudents.length === 0 ? (
                <div className="portal-empty-state">
                  <i className="fas fa-search portal-empty-icon"></i>
                  <h3>No Student Found</h3>
                  <p>No student in {currentClassObj.name} matches your search query "{searchQuery}".</p>
                  <button
                    className="portal-back-btn"
                    onClick={() => setSearchQuery('')}
                  >
                    Reset Filter
                  </button>
                </div>
              ) : (
                /* GRID VIEW */
                <div className="students-grid-view">
                  {filteredClassStudents.map((student) => (
                    <motion.div
                      key={student.id}
                      className="student-card-item"
                      whileHover={{ y: -6 }}
                      onClick={() => handleSelectStudent(student)}
                    >
                      <div className="card-top-badges">
                        <span className="card-roll-tag">
                          Roll {student.rollFormatted}
                        </span>
                        <span className="card-class-tag">
                          {student.className}
                        </span>
                      </div>

                      <div className="student-avatar-frame">
                        <img
                          src={student.image}
                          alt={student.name}
                          className="student-card-img"
                          loading="lazy"
                          onError={(e) => {
                            e.target.onerror = null;
                            e.target.src = `https://ui-avatars.com/api/?name=${encodeURIComponent(student.name)}&background=4f46e5&color=fff&size=200&bold=true`;
                          }}
                        />
                      </div>

                      <h3 className="student-card-name" title={student.name}>
                        {student.name}
                      </h3>

                      <div className="student-card-footer">
                        <button className="view-report-btn" type="button">
                          <i className="fas fa-file-invoice"></i>
                          <span>View Marksheet</span>
                          <i className="fas fa-chevron-right" style={{ fontSize: '0.7rem' }}></i>
                        </button>
                      </div>
                    </motion.div>
                  ))}
                </div>
              )}
            </motion.div>
          )}

          {/* ========================================================================= */}
          {/* STEP 3: SELECTED STUDENT PROGRESS & MARKSHEET SCREEN                      */}
          {/* ========================================================================= */}
          {currentStep === 'marksheet' && selectedStudent && (
            <motion.div
              key="marksheet-screen"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ duration: 0.4 }}
            >
              {/* Top Navigation Bar */}
              <div className="portal-nav-top-bar">
                <button
                  className="portal-back-btn"
                  onClick={() => {
                    setSearchParams({ class: selectedStudent.classKey });
                    window.scrollTo({ top: 0, behavior: 'smooth' });
                  }}
                  type="button"
                >
                  <i className="fas fa-arrow-left"></i>
                  <span>Back to {selectedStudent.className} Students</span>
                </button>

                <div style={{ display: 'flex', gap: '0.6rem' }}>
                  <button
                    className="portal-back-btn"
                    onClick={handlePrevStudent}
                    title="Previous Student (Left Arrow)"
                    type="button"
                  >
                    <i className="fas fa-chevron-left"></i>
                    <span>Prev</span>
                  </button>
                  <button
                    className="portal-back-btn"
                    onClick={handleNextStudent}
                    title="Next Student (Right Arrow)"
                    type="button"
                  >
                    <span>Next</span>
                    <i className="fas fa-chevron-right"></i>
                  </button>
                </div>
              </div>

              {/* Screen-Only Quick Summary Strip (Hidden on A4 Print & PDF Export) */}
              {(() => {
                const currentClassExam = classExamData[selectedStudent.classKey] || {};
                const summaryData = computeStudentMarks(selectedStudent, currentClassExam, classStudentsList, examConfig);
                if (!summaryData) return null;
                return (
                  <div className="marksheet-summary-strip no-print">
                    <div className="summary-strip-card strip-indigo">
                      <div className="summary-strip-icon"><i className="fas fa-clipboard-check"></i></div>
                      <div className="summary-strip-copy">
                        <span className="summary-strip-label">Tests Total</span>
                        <strong className="summary-strip-val">
                          {summaryData.totalTestsSum !== null ? `${summaryData.totalTestsSum} / ${summaryData.totalTestsMax}` : `— / ${summaryData.totalTestsMax}`}
                        </strong>
                      </div>
                    </div>

                    <div className="summary-strip-card strip-green">
                      <div className="summary-strip-icon"><i className="fas fa-book-open"></i></div>
                      <div className="summary-strip-copy">
                        <span className="summary-strip-label">Half-Yearly</span>
                        <strong className="summary-strip-val">
                          {summaryData.totalHySum !== null ? `${summaryData.totalHySum} / ${summaryData.totalHyMax}` : `— / ${summaryData.totalHyMax}`}
                        </strong>
                      </div>
                    </div>

                    <div className="summary-strip-card strip-blue">
                      <div className="summary-strip-icon"><i className="fas fa-chart-line"></i></div>
                      <div className="summary-strip-copy">
                        <span className="summary-strip-label">Overall % & Grade</span>
                        <strong className="summary-strip-val">
                          {summaryData.percentage !== null ? `${summaryData.percentage}% (${summaryData.grade})` : 'Pending'}
                        </strong>
                      </div>
                    </div>

                    <div className="summary-strip-card strip-amber">
                      <div className="summary-strip-icon"><i className="fas fa-trophy"></i></div>
                      <div className="summary-strip-copy">
                        <span className="summary-strip-label">Class Rank</span>
                        <strong className="summary-strip-val">
                          {summaryData.displayRank !== '—' ? summaryData.displayRank : '—'}
                        </strong>
                      </div>
                    </div>
                  </div>
                );
              })()}

              {/* Official Marksheet Document (Matches Full Enhanced Reference Design) */}
              <div className="student-marksheet-section" id="printableMarksheet">
                
                {/* School Header Banner */}
                <div className="marksheet-school-banner">
                  <div className="school-logo-frame">
                    <img
                      src="/images/logo.png"
                      alt="School Emblem"
                      className="school-emblem-img"
                      onError={(e) => {
                        e.target.style.display = 'none';
                      }}
                    />
                  </div>

                  <div className="school-name-block">
                    <h1 className="school-official-name">
                      SHREE JAGDAMBA CONVENT SCHOOL
                    </h1>
                    <div className="school-churu-ornament">
                      <span className="ornament-line"></span>
                      <span className="churu-badge">DHADHERU, CHURU</span>
                      <span className="ornament-line"></span>
                    </div>
                    <div className="school-official-sub">
                      ★ AN ENGLISH MEDIUM CO-EDUCATIONAL SCHOOL ★
                    </div>
                    
                    {/* Ribbon Banner */}
                    <div className="marksheet-report-ribbon-wrap">
                      <div className="marksheet-report-ribbon">
                        ★ PROGRESS REPORT ★
                      </div>
                    </div>

                    <div className="student-main-name">
                      {selectedStudent.name}
                    </div>

                    <div className="student-badge-row">
                      <span className="student-class-pill">
                        CLASS {selectedStudent.classNumber}
                      </span>
                      <span className="session-pill">
                        SESSION: 2026-27
                      </span>
                    </div>
                  </div>

                  <div className="marksheet-student-photo-box">
                    <img
                      src={selectedStudent.image}
                      alt={selectedStudent.name}
                      className="marksheet-student-photo"
                      onError={(e) => {
                        e.target.onerror = null;
                        e.target.src = `https://ui-avatars.com/api/?name=${encodeURIComponent(selectedStudent.name)}&background=0d3b66&color=fff&size=200&bold=true`;
                      }}
                    />
                  </div>
                </div>

                {(() => {
                  const currentClassExam = classExamData[selectedStudent.classKey] || {};
                  const reportData = computeStudentMarks(selectedStudent, currentClassExam, classStudentsList, examConfig);
                  if (!reportData) return null;
                  const hySample = reportData.subjectsData[0];
                  const hasCoScholastic = reportData.subjectsData.some(s => s.isCoScholastic);
                  const testColMaxLabel = hasCoScholastic ? '10 / 5' : '10';
                  const testSumMaxLabel = hasCoScholastic ? '30 / 15' : '30';
                  const hyWLabel = hasCoScholastic ? `${hySample?.hyWrittenMax} / 15` : `${hySample?.hyWrittenMax}`;
                  const hyOLabel = hasCoScholastic ? `${hySample?.hyOralMax} / 20` : `${hySample?.hyOralMax}`;
                  const hyTLabel = hasCoScholastic ? `${hySample?.hyTotalMax} / 35` : `${hySample?.hyTotalMax}`;
                  const yrWLabel = hasCoScholastic ? `${hySample?.yrWrittenMax} / 20` : `${hySample?.yrWrittenMax}`;
                  const yrOLabel = hasCoScholastic ? `${hySample?.yrOralMax} / 30` : `${hySample?.yrOralMax}`;
                  const yrTLabel = hasCoScholastic ? `${hySample?.yrTotalMax} / 50` : `${hySample?.yrTotalMax}`;
                  const grandMaxLabel = hasCoScholastic ? '200 / 100' : '200';

                  return (
                    <>
                      {/* Student Bio Information Card */}
                      <div className="marksheet-bio-card-table">
                        <div className="bio-col-half">
                          <div className="bio-field-item">
                            <span className="bio-field-label">
                              <span className="bio-icon bio-icon-blue">
                                <svg width="9" height="9" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 12c2.7 0 4.8-2.1 4.8-4.8S14.7 2.4 12 2.4 7.2 4.5 7.2 7.2 9.3 12 12 12zm0 2.4c-3.2 0-9.6 1.6-9.6 4.8v2.4h19.2v-2.4c0-3.2-6.4-4.8-9.6-4.8z"/></svg>
                              </span>
                              ROLL NUMBER
                            </span>
                            <span className="bio-colon">:</span>
                            <span className="bio-field-val bio-bold">{selectedStudent.rollFormatted}</span>
                          </div>

                          <div className="bio-field-item">
                            <span className="bio-field-label">
                              <span className="bio-icon bio-icon-blue">
                                <svg width="9" height="9" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a4 4 0 1 1 0 8 4 4 0 0 1 0-8zm-3 9.5h6l2.5 6.5H15v4H9v-4H6.5L9 11.5z"/></svg>
                              </span>
                              MOTHER NAME
                            </span>
                            <span className="bio-colon">:</span>
                            <span className="bio-field-val">
                              {selectedStudent.motherName ? selectedStudent.motherName : <span className="dotted-placeholder">.....................................................</span>}
                            </span>
                          </div>

                          <div className="bio-field-item">
                            <span className="bio-field-label">
                              <span className="bio-icon bio-icon-green">
                                <svg width="9" height="9" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M19 4h-1V2h-2v2H8V2H6v2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 16H5V10h14v10z"/></svg>
                              </span>
                              ATTENDANCE
                            </span>
                            <span className="bio-colon">:</span>
                            <span className="bio-field-val bio-bold">
                              {reportData.attendance && reportData.attendance !== '—' ? reportData.attendance : '—'}
                            </span>
                          </div>

                          <div className="bio-field-item">
                            <span className="bio-field-label">
                              <span className="bio-icon bio-icon-blue">
                                <svg width="9" height="9" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l2.4 5 5.6.8-4 3.9.9 5.5-4.9-2.6-4.9 2.6.9-5.5-4-3.9 5.6-.8L12 2zm-4 15.5V22l4-2 4 2v-4.5l-4 2-4-2z"/></svg>
                              </span>
                              MARKS OBTAINED
                            </span>
                            <span className="bio-colon">:</span>
                            <span className="bio-field-val bio-bold">
                              {reportData.hasExams && reportData.totalObtained !== null
                                ? `${reportData.totalObtained} / ${reportData.totalConductedMax}`
                                : <><span className="dotted-placeholder">...................................</span> / {reportData.maxMarks}</>}
                            </span>
                          </div>
                        </div>

                        <div className="bio-col-half bio-right-col">
                          <div className="bio-field-item">
                            <span className="bio-field-label">
                              <span className="bio-icon bio-icon-blue">
                                <svg width="9" height="9" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 12c2.7 0 4.8-2.1 4.8-4.8S14.7 2.4 12 2.4 7.2 4.5 7.2 7.2 9.3 12 12 12zm0 2.4c-3.2 0-9.6 1.6-9.6 4.8v2.4h19.2v-2.4c0-3.2-6.4-4.8-9.6-4.8z"/></svg>
                              </span>
                              FATHER NAME
                            </span>
                            <span className="bio-colon">:</span>
                            <span className="bio-field-val">
                              {selectedStudent.fatherName ? selectedStudent.fatherName : <span className="dotted-placeholder">.....................................................</span>}
                            </span>
                          </div>

                          <div className="bio-field-item">
                            <span className="bio-field-label">
                              <span className="bio-icon bio-icon-green">
                                <svg width="9" height="9" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7.5 11a3.5 3.5 0 1 1 0-7 3.5 3.5 0 0 1 0 7zm9 9a3.5 3.5 0 1 1 0-7 3.5 3.5 0 0 1 0 7zM5.3 19.7L18.7 4.3l1.4 1.4L6.7 21.1l-1.4-1.4z"/></svg>
                              </span>
                              PERCENTAGE
                            </span>
                            <span className="bio-colon">:</span>
                            <span className="bio-field-val bio-bold">
                              {reportData.percentage !== null ? `${reportData.percentage}%` : '—'}
                            </span>
                          </div>

                          <div className="bio-field-item">
                            <span className="bio-field-label">
                              <span className="bio-icon bio-icon-blue">
                                <svg width="9" height="9" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4 19h4v-7H4v7zm6 0h4V5h-4v14zm6 0h4v-10h-4v10z"/></svg>
                              </span>
                              RANK
                            </span>
                            <span className="bio-colon">:</span>
                            <span className="bio-field-val bio-bold">{reportData.displayRank !== '—' ? reportData.displayRank : '—'}</span>
                          </div>
                        </div>
                      </div>

                      {/* 1. Periodic Tests Table (10 Marks each for main, 5 for co-scholastic) */}
                      <div className="marksheet-section-title-bar">
                        <span>TEST MARKS</span>
                        <span className="mobile-scroll-hint no-print">← Swipe →</span>
                      </div>
                      <div className="marksheet-data-table-wrap">
                        <table className="marksheet-table tests-table">
                          <thead>
                            <tr className="main-header-row">
                              <th className="subject-col-header">SUBJECT</th>
                              <th>FIRST TEST<br/><span className="sub-th-max">(Max Marks: {testColMaxLabel})</span></th>
                              <th>SECOND TEST<br/><span className="sub-th-max">(Max Marks: {testColMaxLabel})</span></th>
                              <th>THIRD TEST<br/><span className="sub-th-max">(Max Marks: {testColMaxLabel})</span></th>
                              <th>TOTAL TEST<br/><span className="sub-th-max">(Max Marks: {testSumMaxLabel})</span></th>
                            </tr>
                          </thead>
                          <tbody>
                            {reportData.subjectsData.map((sub, idx) => (
                              <tr key={idx}>
                                <td className="subject-name-cell">
                                  <div className="subject-cell-inner">
                                    {renderSubjectIcon(sub.name)}
                                    <span className="subject-title-text">{sub.name}</span>
                                  </div>
                                </td>
                                <td className="marks-cell">
                                  {sub.test1 !== null ? (
                                    <><strong className="mark-val">{sub.test1}</strong> <span className="sub-max-label">/ {sub.test1Max}</span></>
                                  ) : (
                                    <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {sub.test1Max}</span></>
                                  )}
                                </td>
                                <td className="marks-cell">
                                  {sub.test2 !== null ? (
                                    <><strong className="mark-val">{sub.test2}</strong> <span className="sub-max-label">/ {sub.test2Max}</span></>
                                  ) : (
                                    <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {sub.test2Max}</span></>
                                  )}
                                </td>
                                <td className="marks-cell">
                                  {sub.test3 !== null ? (
                                    <><strong className="mark-val">{sub.test3}</strong> <span className="sub-max-label">/ {sub.test3Max}</span></>
                                  ) : (
                                    <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {sub.test3Max}</span></>
                                  )}
                                </td>
                                <td className="marks-cell bold-cell sub-total-cell">
                                  {sub.totalTest !== null ? (
                                    <><strong className="mark-val">{sub.totalTest}</strong> <span className="sub-max-label">/ {sub.totalTestMax}</span></>
                                  ) : (
                                    <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {sub.totalTestMax}</span></>
                                  )}
                                </td>
                              </tr>
                            ))}
                          </tbody>
                        </table>
                      </div>

                      {/* 2. Academic Examination Table (Half Yearly, Yearly & Subject Grand Total) */}
                      <div className="marksheet-section-title-bar">
                        <span>EXAMINATION MARKS</span>
                        <span className="mobile-scroll-hint no-print">← Swipe →</span>
                      </div>
                      <div className="marksheet-data-table-wrap">
                        <table className="marksheet-table academic-exam-table">
                          <thead>
                            <tr className="main-header-row">
                              <th rowSpan="2" className="subject-col-header">SUBJECT</th>
                              <th colSpan="3" className="exam-group-green">HALF YEARLY EXAM</th>
                              <th colSpan="3" className="exam-group-blue">YEARLY EXAM</th>
                              <th rowSpan="2" className="subject-col-header grand-total-th">GRAND TOTAL<br/><span className="sub-th-max" style={{ color: '#e2e8f0' }}>(Max: {grandMaxLabel})</span></th>
                            </tr>
                            <tr className="sub-header-row">
                              <th>WRITTEN<br/><span className="sub-th-max">(Max: {hyWLabel})</span></th>
                              <th>ORAL<br/><span className="sub-th-max">(Max: {hyOLabel})</span></th>
                              <th>TOTAL<br/><span className="sub-th-max">(Max: {hyTLabel})</span></th>
                              <th>WRITTEN<br/><span className="sub-th-max">(Max: {yrWLabel})</span></th>
                              <th>ORAL<br/><span className="sub-th-max">(Max: {yrOLabel})</span></th>
                              <th>TOTAL<br/><span className="sub-th-max">(Max: {yrTLabel})</span></th>
                            </tr>
                          </thead>
                          <tbody>
                            {reportData.subjectsData.map((sub, idx) => {
                              const subDoneMax = (sub.test1 !== null ? sub.test1Max : 0)
                                + (sub.test2 !== null ? sub.test2Max : 0)
                                + (sub.test3 !== null ? sub.test3Max : 0)
                                + (sub.hyTotal !== null ? sub.hyTotalMax : 0)
                                + (sub.yrTotal !== null ? sub.yrTotalMax : 0);
                              const subDoneVal = (sub.test1 || 0) + (sub.test2 || 0) + (sub.test3 || 0) + (sub.hyTotal || 0) + (sub.yrTotal || 0);
                              const subPct = subDoneMax > 0 ? Math.min(100, Math.round((subDoneVal / subDoneMax) * 100)) : 0;
                              const barTone = subPct >= 75 ? 'bar-green' : subPct >= 50 ? 'bar-blue' : 'bar-amber';

                              return (
                              <tr key={idx}>
                                <td className="subject-name-cell">
                                  <div className="subject-cell-inner">
                                    {renderSubjectIcon(sub.name)}
                                    <div className="subject-name-stack">
                                      <span className="subject-title-text">{sub.name}</span>
                                      {subDoneMax > 0 && (
                                        <div className="subject-progress-bar-wrap no-print" title={`${subPct}% in ${sub.name}`}>
                                          <div className={`subject-progress-bar-fill ${barTone}`} style={{ width: `${subPct}%` }}></div>
                                        </div>
                                      )}
                                    </div>
                                  </div>
                                </td>
                                <td className="marks-cell">
                                  {sub.hyWritten !== null ? (
                                    <><strong className="mark-val">{sub.hyWritten}</strong> <span className="sub-max-label">/ {sub.hyWrittenMax}</span></>
                                  ) : (
                                    <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {sub.hyWrittenMax}</span></>
                                  )}
                                </td>
                                <td className="marks-cell">
                                  {sub.hyOralMax !== null ? (
                                    sub.hyOral !== null ? (
                                      <><strong className="mark-val">{sub.hyOral}</strong> <span className="sub-max-label">/ {sub.hyOralMax}</span></>
                                    ) : (
                                      <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {sub.hyOralMax}</span></>
                                    )
                                  ) : (
                                    <span className="empty-cell-dash">—</span>
                                  )}
                                </td>
                                <td className="marks-cell bold-cell sub-total-cell">
                                  {sub.hyTotal !== null ? (
                                    <><strong className="mark-val">{sub.hyTotal}</strong> <span className="sub-max-label">/ {sub.hyTotalMax}</span></>
                                  ) : (
                                    <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {sub.hyTotalMax}</span></>
                                  )}
                                </td>
                                <td className="marks-cell">
                                  {sub.yrWritten !== null ? (
                                    <><strong className="mark-val">{sub.yrWritten}</strong> <span className="sub-max-label">/ {sub.yrWrittenMax}</span></>
                                  ) : (
                                    <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {sub.yrWrittenMax}</span></>
                                  )}
                                </td>
                                <td className="marks-cell">
                                  {sub.yrOralMax !== null ? (
                                    sub.yrOral !== null ? (
                                      <><strong className="mark-val">{sub.yrOral}</strong> <span className="sub-max-label">/ {sub.yrOralMax}</span></>
                                    ) : (
                                      <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {sub.yrOralMax}</span></>
                                    )
                                  ) : (
                                    <span className="empty-cell-dash">—</span>
                                  )}
                                </td>
                                <td className="marks-cell bold-cell sub-total-cell">
                                  {sub.yrTotal !== null ? (
                                    <><strong className="mark-val">{sub.yrTotal}</strong> <span className="sub-max-label">/ {sub.yrTotalMax}</span></>
                                  ) : (
                                    <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {sub.yrTotalMax}</span></>
                                  )}
                                </td>
                                <td className="marks-cell bold-cell sub-total-cell">
                                  {sub.subTotal !== null ? (
                                    <><strong className="mark-val">{sub.subTotal}</strong> <span className="sub-max-label">/ {sub.totalMax}</span></>
                                  ) : (
                                    <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {sub.totalMax}</span></>
                                  )}
                                </td>
                              </tr>
                            );
                            })}
                          </tbody>
                          <tfoot>
                            <tr className="exam-summary-footer-row">
                              <td className="subject-name-cell"><div className="subject-cell-inner"><strong>TOTAL</strong></div></td>
                              <td colSpan="2" className="marks-cell footer-muted-label">Half-Yearly Total</td>
                              <td className="marks-cell bold-cell">
                                {reportData.totalHySum !== null ? (
                                  <><strong className="mark-val">{reportData.totalHySum}</strong> <span className="sub-max-label">/ {reportData.totalHyMax}</span></>
                                ) : (
                                  <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {reportData.totalHyMax}</span></>
                                )}
                              </td>
                              <td colSpan="2" className="marks-cell footer-muted-label">Yearly Total</td>
                              <td className="marks-cell bold-cell">
                                {reportData.totalYrSum !== null ? (
                                  <><strong className="mark-val">{reportData.totalYrSum}</strong> <span className="sub-max-label">/ {reportData.totalYrMax}</span></>
                                ) : (
                                  <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {reportData.totalYrMax}</span></>
                                )}
                              </td>
                              <td className="marks-cell bold-cell">
                                {reportData.hasExams && reportData.totalObtained !== null ? (
                                  <><strong className="mark-val">{reportData.totalObtained}</strong> <span className="sub-max-label">/ {reportData.totalConductedMax}</span></>
                                ) : (
                                  <><span className="empty-cell-dash">—</span> <span className="sub-max-label">/ {reportData.maxMarks}</span></>
                                )}
                              </td>
                            </tr>
                          </tfoot>
                        </table>
                      </div>

                      {/* 3. Formative Assessment (Evaluation) Table */}
                      <div className="marksheet-section-title-bar formative-bar">
                        FORMATIVE ASSESSMENT (EVALUATION)
                      </div>
                      <div className="marksheet-data-table-wrap">
                        <table className="marksheet-table formative-eval-table">
                          <thead>
                            <tr className="main-header-row">
                              <th className="subject-col-header">SUBJECT</th>
                              <th className="eval-th-green">FIRST<br/>EVALUATION</th>
                              <th className="eval-th-teal">SECOND<br/>EVALUATION</th>
                              <th className="eval-th-blue">THIRD<br/>EVALUATION</th>
                              <th className="eval-th-purple">FOURTH<br/>EVALUATION</th>
                              <th className="eval-th-orange">FIFTH<br/>EVALUATION</th>
                              <th className="eval-th-navy">OVERALL</th>
                            </tr>
                          </thead>
                          <tbody>
                            {reportData.subjectsData.map((sub, idx) => (
                              <tr key={idx}>
                                <td className="subject-name-cell">
                                  <div className="subject-cell-inner">
                                    {renderSubjectIcon(sub.name)}
                                    <span className="subject-title-text">{sub.name}</span>
                                  </div>
                                </td>
                                <td className="grade-cell">{reportData.hasMarks ? reportData.grade : ''}</td>
                                <td className="grade-cell">{reportData.hasMarks ? reportData.grade : ''}</td>
                                <td className="grade-cell">{reportData.hasMarks ? reportData.grade : ''}</td>
                                <td className="grade-cell">{reportData.hasMarks ? reportData.grade : ''}</td>
                                <td className="grade-cell">{reportData.hasMarks ? reportData.grade : ''}</td>
                                <td className="grade-cell bold-cell">{reportData.hasMarks ? reportData.grade : ''}</td>
                              </tr>
                            ))}
                          </tbody>
                        </table>
                      </div>

                      {/* Bottom 3 Cards Grid: Grading Scale | Teacher's Remarks | Personality */}
                      <div className="marksheet-middle-cards-grid">
                        {/* Card 1: Grading Scale */}
                        <div className="middle-card grading-card">
                          <div className="middle-card-header blue-text">
                            <i className="fas fa-chart-pie"></i>
                            <span>GRADING SCALE</span>
                          </div>
                          <div className="grading-scale-body">
                            <table className="mini-grading-table">
                              <tbody>
                                <tr>
                                  <td className="g-cell-bold">A+</td>
                                  <td>90% &amp; above</td>
                                  <td>Outstanding</td>
                                </tr>
                                <tr>
                                  <td className="g-cell-bold">A</td>
                                  <td>75% – 89%</td>
                                  <td>Excellent</td>
                                </tr>
                                <tr>
                                  <td className="g-cell-bold">B</td>
                                  <td>60% – 74%</td>
                                  <td>Very Good</td>
                                </tr>
                                <tr>
                                  <td className="g-cell-bold">C</td>
                                  <td>45% – 59%</td>
                                  <td>Good</td>
                                </tr>
                                <tr>
                                  <td className="g-cell-bold">D</td>
                                  <td>33% – 44%</td>
                                  <td>Satisfactory</td>
                                </tr>
                                <tr>
                                  <td className="g-cell-bold">F</td>
                                  <td>Below 33%</td>
                                  <td>Needs Support</td>
                                </tr>
                              </tbody>
                            </table>
                          </div>
                        </div>

                        {/* Card 2: Teacher's Remarks */}
                        <div className="middle-card remarks-card">
                          <div className="middle-card-header blue-text">
                            <i className="fas fa-edit"></i>
                            <span>TEACHER'S REMARKS</span>
                          </div>
                          <div className="remarks-card-body">
                            <div className="remarks-dotted-lines">
                              <div className="remark-line-dotted first-line">
                                {reportData.remark ? reportData.remark : ''}
                              </div>
                              <div className="remark-line-dotted"></div>
                              <div className="remark-line-dotted"></div>
                              <div className="remark-line-dotted"></div>
                            </div>
                            <div className="book-pen-illustration">
                              <img
                                src="/images/icons/book.png"
                                alt="Remarks Book and Pen"
                                className="book-pen-img"
                                onError={(e) => {
                                  e.target.style.display = 'none';
                                }}
                              />
                            </div>
                          </div>
                        </div>

                        {/* Card 3: Personality Development */}
                        <div className="middle-card personality-card">
                          <div className="middle-card-header orange-text">
                            <i className="fas fa-user-circle"></i>
                            <span>PERSONALITY DEVELOPMENT</span>
                          </div>
                          <div className="personality-card-body">
                            <table className="personality-table">
                              <tbody>
                                <tr>
                                  <td className="trait-label">Discipline</td>
                                  <td className="trait-stars">★★★★★</td>
                                </tr>
                                <tr>
                                  <td className="trait-label">Sincerity</td>
                                  <td className="trait-stars">★★★★★</td>
                                </tr>
                                <tr>
                                  <td className="trait-label">Confidence</td>
                                  <td className="trait-stars">★★★★★</td>
                                </tr>
                                <tr>
                                  <td className="trait-label">Behaviour</td>
                                  <td className="trait-stars">★★★★★</td>
                                </tr>
                                <tr>
                                  <td className="trait-label">Neatness</td>
                                  <td className="trait-stars">★★★★★</td>
                                </tr>
                              </tbody>
                            </table>
                          </div>
                        </div>
                      </div>

                      {/* Footer Signatures and Rosette Badge Strip */}
                      <div className="marksheet-footer-signatures-row">
                        {/* Left Signature Block */}
                        <div className="footer-sig-block left-sig">
                          <div className="footer-deco-icon">
                            <i className="fas fa-book-reader"></i>
                          </div>
                          <div className="sig-action-area">
                            <div className="sig-solid-line"></div>
                            <span className="sig-title-text">CLASS TEACHER SIGNATURE</span>
                          </div>
                        </div>

                        {/* Center Rosette Badge (Using provided badge.png) */}
                        <div className="footer-rosette-badge">
                          <img
                            src="/images/icons/badge.png"
                            alt="Keep Up The Good Work"
                            className="footer-rosette-img"
                            onError={(e) => {
                              e.target.style.display = 'none';
                            }}
                          />
                        </div>

                        {/* Right Signature Block */}
                        <div className="footer-sig-block right-sig">
                          <div className="sig-action-area">
                            <div className="sig-solid-line"></div>
                            <span className="sig-title-text">PRINCIPAL SIGNATURE</span>
                          </div>
                          <div className="footer-deco-icon">
                            <i className="fas fa-graduation-cap"></i>
                          </div>
                        </div>
                      </div>

                    </>
                  );
                })()}

              </div>

              {/* ========================================================================= */}
              {/* SAVE AS PDF BUTTON                                                        */}
              {/* ========================================================================= */}
              <div className="marksheet-download-action-bar">
                <div className="download-action-buttons">
                  <button
                    className="btn-download-locked"
                    onClick={handleDownloadPdf}
                    disabled={exportingPdf}
                    type="button"
                  >
                    <i className={`fas ${exportingPdf ? 'fa-spinner fa-spin' : 'fa-download'}`}></i>
                    <span>{exportingPdf ? 'Generating A4 PDF...' : 'Download PDF (A4)'}</span>
                  </button>
                  <button
                    className="btn-print-preview"
                    onClick={handlePrint}
                    type="button"
                  >
                    <i className="fas fa-print"></i>
                    <span>Print / Save A4 PDF</span>
                  </button>
                  {currentClassObj?.majorTestPdf && (
                    <a
                      href={currentClassObj.majorTestPdf}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="btn-print-preview major-test-quick-btn oct"
                      title={`View ${currentClassObj.name} October Major Test Official PDF`}
                    >
                      <i className="fas fa-file-pdf"></i>
                      <span>Oct Test PDF</span>
                    </a>
                  )}
                  {currentClassObj?.septemberMajorTestPdf && (
                    <a
                      href={currentClassObj.septemberMajorTestPdf}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="btn-print-preview major-test-quick-btn sep"
                      title={`View ${currentClassObj.name} September Major Test Official PDF`}
                    >
                      <i className="fas fa-history"></i>
                      <span>Sep Test PDF</span>
                    </a>
                  )}
                </div>

                <div className="download-session-notice">
                  <i className="fas fa-info-circle"></i>
                  <span>Format: <strong>A4 Portrait (Single Page)</strong>. When saving, ensure <em>Destination: Save as PDF</em> is selected.</span>
                </div>
              </div>

              {/* Classmates Quick Carousel at Bottom */}
              <div className="marksheet-classmates-strip">
                <div className="strip-title">
                  <i className="fas fa-users"></i>
                  <span>Browse Classmates in {selectedStudent.className}:</span>
                </div>
                <div className="strip-carousel">
                  {classStudentsList.map(cStudent => {
                    const isCurrent = cStudent.id === selectedStudent.id;
                    return (
                      <button
                        key={cStudent.id}
                        className={`strip-student-pill ${isCurrent ? 'current' : ''}`}
                        onClick={() => {
                          setSearchParams({ class: cStudent.classKey, student: cStudent.id });
                          window.scrollTo({ top: 0, behavior: 'smooth' });
                        }}
                        type="button"
                      >
                        <img
                          src={cStudent.image}
                          alt=""
                          className="strip-thumb"
                          onError={(e) => {
                            e.target.onerror = null;
                            e.target.src = `https://ui-avatars.com/api/?name=${encodeURIComponent(cStudent.name)}&size=50`;
                          }}
                        />
                        <span>Roll {cStudent.rollFormatted} {cStudent.name.split(' ')[0]}</span>
                      </button>
                    );
                  })}
                </div>
              </div>

            </motion.div>
          )}

        </div>
      </section>

      {/* ========================================================================= */}
      {/* NOTICE MODAL: MARKSHEET DOWNLOAD NOTICE                                   */}
      {/* ========================================================================= */}
      <AnimatePresence>
        {showDownloadNotice && (
          <div className="notice-modal-backdrop" onClick={() => setShowDownloadNotice(false)}>
            <motion.div
              className="notice-modal-card"
              onClick={(e) => e.stopPropagation()}
              initial={{ opacity: 0, scale: 0.9, y: 20 }}
              animate={{ opacity: 1, scale: 1, y: 0 }}
              exit={{ opacity: 0, scale: 0.9, y: 20 }}
            >
              <div className="notice-modal-icon">
                <i className="fas fa-clock"></i>
              </div>

              <h3 className="notice-modal-title">Official Download Notice</h3>
              
              <p className="notice-modal-desc">
                The official downloadable PDF marksheet with authentication stamp will be available once the complete <strong>Session 2026-27</strong> annual academic session and final evaluations conclude.
                <br /><br />
                You can currently use the <strong>"Print / Preview Copy"</strong> option to view or print the interim student record.
              </p>

              <div style={{ display: 'flex', gap: '0.8rem', justifyContent: 'center' }}>
                <button
                  className="btn-print-preview"
                  onClick={() => {
                    setShowDownloadNotice(false);
                    handlePrint();
                  }}
                  type="button"
                >
                  <i className="fas fa-print"></i>
                  <span>Print Preview</span>
                </button>

                <button
                  className="notice-modal-btn"
                  onClick={() => setShowDownloadNotice(false)}
                  type="button"
                >
                  Got It
                </button>
              </div>
            </motion.div>
          </div>
        )}
      </AnimatePresence>
    </main>
  );
}
