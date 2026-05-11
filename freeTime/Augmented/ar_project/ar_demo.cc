#include <opencv2/opencv.hpp>
#include <opencv2/aruco.hpp>
#include <iostream>

int main() {
    cv::VideoCapture cap(0);
    if (!cap.isOpened()) return -1;

    cv::Ptr<cv::aruco::Dictionary> dict = cv::aruco::getPredefinedDictionary(cv::aruco::DICT_4X4_50);
    cv::Mat frame;

    // Camera calibration (identity for now, replace with real calibration for better AR)
    cv::Mat cameraMatrix = cv::Mat::eye(3,3,CV_64F);
    cv::Mat distCoeffs = cv::Mat::zeros(5,1,CV_64F);

    while (true) {
        cap >> frame;
        if (frame.empty()) break;

        std::vector<int> ids;
        std::vector<std::vector<cv::Point2f>> corners;

        cv::aruco::detectMarkers(frame, dict, corners, ids);
        if (!ids.empty()) {
            cv::aruco::drawDetectedMarkers(frame, corners);

            std::vector<cv::Vec3d> rvecs, tvecs;
            cv::aruco::estimatePoseSingleMarkers(corners, 0.05, cameraMatrix, distCoeffs, rvecs, tvecs);

            for (size_t i = 0; i < ids.size(); i++) {
                cv::aruco::drawAxis(frame, cameraMatrix, distCoeffs, rvecs[i], tvecs[i], 0.05);
                // rvecs[i] = rotation, tvecs[i] = translation for OpenGL
            }
        }

        cv::imshow("AR Marker Detection", frame);
        if (cv::waitKey(1) == 27) break; // ESC to quit
    }
    cap.release();
    return 0;
}