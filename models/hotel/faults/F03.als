sig Room {}
sig Guest { stays: set Room }

fact OneRoomPerGuest {
  all g: Guest | lone g.stays
}

fact RoomExclusive {
  all r: Room | lone stays.r
}

fact NoStrandedGuests {
  all g: Guest | some g.stays
}
