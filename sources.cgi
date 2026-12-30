use strict;
use JSON::PP;
open my $fh, '<', '/usage/state.json' or die $!;
local $/;
my $d=decode_json(<$fh>);
print "Content-Type: application/json\r\nCache-Control: no-store\r\n\r\n";
print encode_json({timezone=>$d->{timezone},start=>$d->{start},interfaces=>$d->{interfaces}});
