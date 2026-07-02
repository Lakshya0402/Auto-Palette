import numpy as np
from sklearn.cluster import MiniBatchKMeans
from skimage.color import rgb2lab, lab2rgb

def rgb_to_hex(rgb):
    return "#{:02x}{:02x}{:02x}".format(
        int(rgb[0]),
        int(rgb[1]),
        int(rgb[2])
    )

def extract_palette(pixels,n = 5):
    norm_pixels = pixels / 255.0 
    kmeans = MiniBatchKMeans(
        random_state = 42,
        n_clusters = n,
        n_init = 10,
        batch_size = 1024
    )

    lab_pixels = rgb2lab(norm_pixels.reshape(-1,1,3))
    lab_pixels = lab_pixels.reshape(-1,3)

    labels = kmeans.fit_predict(lab_pixels)
    cluster_centers = kmeans.cluster_centers_

    cluster_counts = np.bincount(labels,minlength = n)
    total_pixels = len(labels)
    cluster_per = (cluster_counts / total_pixels) * 100

    cluster_center_rgb = cluster_centers.reshape(-1,1,3)
    cluster_center_rgb = lab2rgb(cluster_center_rgb)
    cluster_center_rgb = cluster_center_rgb.reshape(-1,3)
    cluster_center_rgb = np.clip(cluster_center_rgb * 255, 0, 255).astype(int)

    palette = []

    for i in range(n):
        rgb = tuple(int(channel) for channel in cluster_center_rgb[i])
        hex_color = rgb_to_hex(rgb)
        palette.append({
            "rgb" : rgb,
            "hex" : hex_color,
            "percentage" : round(cluster_per[i],2)
        })   

    palette = sorted(
                palette,
                key = lambda color : color["percentage"],
                reverse = True
                )

    return palette             
