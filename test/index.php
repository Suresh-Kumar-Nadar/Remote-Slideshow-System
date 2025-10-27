<?php
// Simulated data (You can replace this with dynamic data from a database or file system)
$links = [
    // New URLs added here
    ['file' => 'https://bovonto.s3.ap-south-1.amazonaws.com/photobooth/Screenshot+2025-02-17+074253.png', 'timestamp' => '2025-02-17 07:42'],
    ['file' => 'https://bovonto.s3.ap-south-1.amazonaws.com/photobooth/image-1743698993008.jpg', 'timestamp' => '2025-02-17 07:45'],
    ['file' => 'https://bovonto.s3.ap-south-1.amazonaws.com/photobooth/image-1743657717220.png', 'timestamp' => '2025-02-17 07:50'],
    ['file' => 'https://bovonto.s3.ap-south-1.amazonaws.com/photobooth/image-1743605547376.jpg', 'timestamp' => '2025-02-17 07:55']
];

// Get the current date (change if needed, but for this example it will display Delhi)
$location = "Delhi";
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>File Links Display</title>
</head>
<body>
    <h2 style="font-family:sans-serif;"><?php echo $location; ?>:</h2>
    <ul>
        <?php
        // Loop through the $links array and display each link with its timestamp
        foreach ($links as $link) {
            // Format the timestamp
            $formattedTime = date('d M Y, h:i A', strtotime($link['timestamp']));
        ?>
            <li>
                <a href="<?php echo $link['file']; ?>" target="_blank"><?php echo $link['file']; ?></a>
                <small>(<?php echo $formattedTime; ?>)</small>
            </li>
        <?php } ?>
    </ul>
</body>
</html>
