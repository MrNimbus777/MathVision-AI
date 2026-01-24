//cmp:-lws2_32 -pthread
#include <string>

#include <plugin.hpp>
#include <request.hpp>
#include <json.hpp>
#include <vector>
#include <cstdint>
#include <winsock2.h>
#include <ws2tcpip.h>
#include <thread>
#pragma comment(lib, "ws2_32.lib")

class Plugin : public IPlugin {
private:
    SOCKET sock;

public:
    void onLoad() override {
        WSADATA wsa;
        if (WSAStartup(MAKEWORD(2,2), &wsa) != 0) {
            _LOGGER_->log("WSAStartup failed");
            return;
        }

        STARTUPINFO si{};
        PROCESS_INFORMATION pi{};
        si.cb = sizeof(si);
        
        LPCSTR cmd = "python app/handlers/python/main.py";

        if (!CreateProcessA(
                nullptr,       // No module name
                (LPSTR)cmd,    // Command line
                nullptr,       // Process handle not inheritable
                nullptr,       // Thread handle not inheritable
                FALSE,         // Set handle inheritance to FALSE
                CREATE_NEW_CONSOLE,
                nullptr,       // Use parent's environment block
                nullptr,       // Use parent's starting directory 
                &si,
                &pi
            )) 
        {
            _LOGGER_->error("Failed to launch Python script");
            return;
        }

        CloseHandle(pi.hThread);
        CloseHandle(pi.hProcess);

        const char* host = "127.0.0.1";
        int port = 50505;

        while (true) {
            sock = socket(AF_INET, SOCK_STREAM, 0);
            if (sock == INVALID_SOCKET) {
                _LOGGER_->error("Failed to create socket");
                return;
            }

            sockaddr_in addr{};
            addr.sin_family = AF_INET;
            addr.sin_port = htons(port);
            inet_pton(AF_INET, host, &addr.sin_addr);

            if (connect(sock, (sockaddr*)&addr, sizeof(addr)) == 0) {
                _LOGGER_->log("Connected to Python server!");
                break;
            }

            closesocket(sock);
            _LOGGER_->log("Waiting for Python Server Startup...");
            std::this_thread::sleep_for(std::chrono::milliseconds(100));
        }
    }
    Response handle(Request& request) override {
        Response response;
        response.setContentType("application/json");

        if (request.headers["Content-Type"].find("image/jpeg") == std::string::npos) {
            response.setBody(R"({"error":"Wrong content type")");
            return response;
        }

        std::string msg = "{\"image\":\"" + request.body + "\"}\n";
        send(sock, msg.c_str(), msg.size(), 0);

        char buffer[4096];
        int len = recv(sock, buffer, sizeof(buffer) - 1, 0);
        if (len <= 0) {
            response.setBody(R"({"error":"ML server disconnected"})");
            return response;
        }

        buffer[len] = 0;
        auto json = nlohmann::json::parse(buffer);
        response.setBody(json.dump());
        return response;
    }

    bool isHeavy() override { return true; }

    ~Plugin() {
        closesocket(sock);
        WSACleanup();
    }
};


PLUGIN_EXPORT IPlugin *create() { return new Plugin; }