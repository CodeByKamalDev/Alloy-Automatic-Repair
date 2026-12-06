sig Author {}
sig Fine {}
sig Book { author: set Author }
sig Member { borrowed: set Book, fines: set Fine }

fact BookHasAuthor {
  all b: Book | some b.author
}

fact MaxLoans {
  all m: Member | #m.borrowed <= 2
}

fact SingleBorrower {
  all b: Book | lone borrowed.b
}

fact FinedCannotBorrow {
  all m: Member | some m.fines implies lone m.borrowed
}
