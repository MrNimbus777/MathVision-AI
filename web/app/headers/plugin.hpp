#ifndef PLUGIN_HPP
#define PLUGIN_HPP

#ifdef _WIN32
#define PLUGIN_EXPORT extern "C" __declspec(dllexport)
#else
#define PLUGIN_EXPORT extern "C"
#endif

#include <memory>
#include <string>
#include <vector>
#include <functional>

#include "request.hpp"

class ILogger {
   public:
    virtual void log(const std::string&) = 0;
    virtual void warning(const std::string&) = 0;
    virtual void error(const std::string&) = 0;
    virtual ~ILogger() = default;
};

class IWebSocket {
   public:
    virtual void send(const std::string &message) = 0;
    virtual void registerKey(const std::string &) = 0;
    virtual const std::string &getKey() = 0;
    virtual void setOnRecieve(std::function<void(const std::string &)> func) = 0;
    virtual void setOnClose(std::function<void()>) = 0;
    virtual ~IWebSocket() = default;
};
class IWebSocketPool {
   public:
    virtual IWebSocket *getSocket(const std::string &key) = 0;
    virtual IWebSocket *make_from_request(Request &request) = 0;
    virtual void putSocket(const std::string &key, IWebSocket *ws) = 0;
    virtual void erase_and_close(const std::string &key) = 0;
    virtual ~IWebSocketPool() = default;
};

class IPlugin {
   public:
    virtual Response handle(Request&) = 0;
    virtual bool isHeavy(){return false;};
    virtual void onLoad(){};
    virtual ~IPlugin() = default;

   protected:
    ILogger* _LOGGER_ = nullptr;
    IWebSocketPool* _WEBSOCKETS_ = nullptr;
};

#endif