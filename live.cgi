use strict;
print "Content-Type: application/json\r\nCache-Control: no-store\r\n\r\n";
if (open my $fh, '<', '/live/live.json') {
    local $/;
    my $data = <$fh>;
    print time - (stat $fh)[9] < 9 ? $data : '{}';
} else {
    print '{}';
}
