
//تعریف موجودیت دانشجو
sig Student {
    //تعریف رابطه : هر دانشچو می تواند با مجموعه ای از گروه ها رابطه داشته باشد
    groups: set Group
}

// تعریف موجودیت گروه
sig Group {}
// تعریف قانون: تمام دانشجوها باید دقیقا عضو یک گروه باشد
//lone یک یا بدون گروه
//some حداقل یک گروه
fact MembershipRule {
    all s: Student | some s.groups
}
// همان قانون را به عنوان خاصیت برای بررسی بیان میکند
assert EveryStudentHasOneGroup {
    all s: Student | one s.groups
}
// اجرای بررسی
check EveryStudentHasOneGroup
    for exactly 3 Student, exactly 2 Group
