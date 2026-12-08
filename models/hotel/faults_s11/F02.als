sig Room {}
sig Guest { stays: set Room }

fact OneRoomPerGuest {
  all g: Guest | lone g.stays
}

fact RoomExclusive {
  all r: Room | lone stays.r
}

fact UsedHotel {
  some Guest
}

fact NoStrandedGuests {
  some g: Guest | some g.stays
}
